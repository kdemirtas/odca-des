# Golden recordings per platform

Decision D-2026-12-18-4. A golden recording reproduces only on the platform it was made on.

## The finding
The same odca-des code, the same locked dependencies, gives different numbers on Kerem's Ubuntu
laptop (HP, x86_64) and on his Mac (Apple silicon, arm64). Found on 2026-12-18: in a fresh
venv on the Mac, 22 of the 30 golden runs recorded on the laptop failed on the unchanged
`main`, every run with many human drivers, while the 8 high-AV runs passed; the same under
Python 3.10, 3.11, 3.12 and 3.13 from `uv.lock`. Two runs in one environment agree exactly, and
numpy's exponential, lognormal and normal streams are identical across the lock's numpy
versions, so the difference sits in the platform's arithmetic (the C library's `exp` and
`log`, which the human-driver trait draws go through, are the first suspect), not in the
package. A chaotic simulation turns one last-bit difference into different lane changes.

## The rule
- Each golden folder `tests/golden/<paper>/` holds one recording per platform,
  `fingerprint-<system>-<machine>.json`: `<system>` is `platform.system()` in lower case
  (`linux`, `darwin`), `<machine>` is `platform.machine()` (`x86_64`, `arm64`, `aarch64`).
- A recording names its platform inside too: `"platform": {"tag", "python", "numpy"}`. The tag
  must equal the file name (a test checks it); the Python and numpy versions are information,
  not part of the match. The laptop recordings made before this rule carry `null` for both.
- `tests/test_golden.py` compares a run against the recording of the platform it runs on. Where
  the folder has none, every run of that paper skips with a notice naming the platforms that do
  have one; a skipped golden proves nothing, so a change that must not move a number is
  checked on a platform with a recording.
- A re-record writes this platform's file only, and the STATUS entry names the platform and the
  decision it was re-recorded under. The other platforms' files stay as they are until someone
  re-records them there.

## Adding a platform recording
On the new platform, with the code at the commit the other recordings hold (or under the
decision that re-records them):

    uv run pytest tests/test_golden.py --write-golden -p no:xdist

The write runs without xdist, because every run of a paper writes the same file. Commit the new
`fingerprint-<tag>.json` with a STATUS line that says which platform, which commit, and which
paper numbers were restated from it.

## The papers
Every paper number of paper-lc-logistic's Transportmetrica B revision is restated from Mac runs
on odca-des 0.4.0 (Kerem, 2026-12-18). The laptop recordings stay as the record of what the
laptop produced; the Mac does not reproduce them, and need not.
