"""Golden fingerprints: every paper that uses odca-des must reproduce its recorded runs exactly.

One directory per paper under tests/golden/, holding that paper's parameter values (config.py),
its scenario definitions (scenarios.py) and one recording per platform,
fingerprint-<system>-<machine>.json (for example fingerprint-linux-x86_64.json,
fingerprint-darwin-arm64.json). A recording names the platform it was made on and reproduces
only there: the same code gives different numbers on another operating system or machine
architecture (D-2026-12-18-4). The test compares against the recording of the platform it runs
on and skips, naming the platforms that have one, where there is none.

A change that makes a fingerprint differ is not neutral: it needs a bug-fix decision and a
re-recorded fingerprint (D-2026-09-19-8). Record this platform's file with
`uv run pytest tests/test_golden.py --write-golden -p no:xdist` (docs/golden-platforms.md).
"""

import importlib
import json
import platform
import sys
from pathlib import Path

import numpy
import pytest

GOLDEN_DIR = Path(__file__).resolve().parent / "golden"
EXCLUDED_STATS = {"wall_time_s"}  # machine-dependent
PLATFORM_TAG = f"{platform.system().lower()}-{platform.machine()}"
RECORDING_PREFIX = "fingerprint-"


def _load_paper(paper_dir: Path):
    """Import one paper's config and scenarios.

    Every paper names its modules `config` and `scenarios`, so both are dropped from the module
    cache before each paper loads; runs collected for an earlier paper keep their own objects.
    """
    for name in ("config", "scenarios"):
        sys.modules.pop(name, None)
    sys.path.insert(0, str(paper_dir))
    try:
        return importlib.import_module("scenarios")
    finally:
        sys.path.remove(str(paper_dir))


def _cases():
    for paper_dir in sorted(p for p in GOLDEN_DIR.iterdir() if p.is_dir()):
        scenarios = _load_paper(paper_dir)
        for run_id, run in scenarios.golden_runs():
            yield pytest.param(paper_dir, run_id, run, id=f"{paper_dir.name}:{run_id}")


def _fingerprint(stats, counters):
    return {
        "stats": {k: v for k, v in sorted(stats.items()) if k not in EXCLUDED_STATS},
        "counters": dict(sorted(counters.items())),
    }


def recording_path(paper_dir: Path, tag: str = PLATFORM_TAG) -> Path:
    """The recording file of `paper_dir` for the platform `tag`."""
    return paper_dir / f"{RECORDING_PREFIX}{tag}.json"


def recorded_platforms(paper_dir: Path):
    """The platform tags `paper_dir` holds a recording for, sorted."""
    return sorted(p.name[len(RECORDING_PREFIX):-len(".json")]
                  for p in paper_dir.glob(f"{RECORDING_PREFIX}*.json"))


def _this_platform() -> dict:
    """The platform block of a recording made here: tag, Python and numpy versions."""
    return {"tag": PLATFORM_TAG, "python": platform.python_version(), "numpy": numpy.__version__}


CASES = list(_cases())
PAPER_DIRS = sorted({paper_dir for paper_dir, _, _ in (case.values for case in CASES)})


def test_goldens_exist():
    assert CASES, f"no golden runs found under {GOLDEN_DIR}"
    for paper_dir in PAPER_DIRS:
        assert recorded_platforms(paper_dir), f"{paper_dir.name} has no recording at all"


@pytest.mark.parametrize("paper_dir", PAPER_DIRS, ids=lambda p: p.name)
def test_every_recording_names_the_platform_in_its_file_name(paper_dir):
    for tag in recorded_platforms(paper_dir):
        recorded = json.loads(recording_path(paper_dir, tag).read_text())
        assert recorded["platform"]["tag"] == tag, recording_path(paper_dir, tag)
        assert set(recorded["platform"]) == {"tag", "python", "numpy"}


@pytest.mark.parametrize("paper_dir,run_id,run", CASES)
def test_golden(paper_dir, run_id, run, request):
    path = recording_path(paper_dir)
    writing = request.config.getoption("--write-golden")
    if not path.exists() and not writing:
        pytest.skip(f"{paper_dir.name} has no golden recording for {PLATFORM_TAG}; recorded on: "
                    f"{', '.join(recorded_platforms(paper_dir))}. Record one with --write-golden")
    actual = _fingerprint(*run())
    if writing:
        recorded = (json.loads(path.read_text()) if path.exists()
                    else {"platform": _this_platform(), "runs": {}})
        recorded["platform"] = _this_platform()
        recorded["runs"][run_id] = actual
        path.write_text(json.dumps(recorded, indent=1) + "\n")
        return
    recorded = json.loads(path.read_text())
    assert actual == recorded["runs"][run_id]
