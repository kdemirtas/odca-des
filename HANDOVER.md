# HANDOVER: odca-des
Type: generic
Resume point. Full detail in `STATUS.md` (top blockquote); shape of the code in `ARCHITECTURE.md`.

## CURRENT: golden copy of paper-lc-logistic's model files synced, shipped (2026-12-19)
- Shipped from `claudine/2026-12-19-045809-odca-des` with Kerem's OK (STATUS 2026-12-19):
  `tests/golden/paper_lc_logistic/models/` `mobil.py`, `gipps_lc.py` and `neighbours.py` copied
  from the paper's main (revision 3), which added a `destination_guard` switch to the MOBIL and
  Gipps baselines, default on. No golden moved: 195 passed, 3 skipped on the Mac, all 30 golden
  runs exact, no fingerprint file changed. The paper's `test_golden_copy_is_identical` passes
  again on this merge.

**RESUME:** tag `v0.4.0` on the merge commit of the 0.4.0 PR (STATUS 2026-12-18 names it) and
publish the GitHub release `odca-des 0.4.0`, as for 0.3.0; check Zenodo adds 0.4.0 (and 0.3.0)
under concept 23117203. Then paper-lc-logistic installs `v0.4.0` on the Mac and reruns every
experiment there (its plan D1, D9; D-2026-12-18-4). Still open: A-2026-10-03-3 to -5,
A-2026-11-05-1, -2, A-2026-12-18-1, -2, -4, -6.

## Earlier: destination weight before the rate conversion; release 0.4.0 merged, tag pending (2026-12-18)
- Shipped from `claudine/2026-12-18-194808-odca-des` with Kerem's OK (STATUS 2026-12-18).
  Reviewer 1 of paper-lc-logistic (Transportmetrica B, TTRB-2026-0848, major revision) found that
  the destination weight was applied after the rate conversion, so the weighted DLC probability
  depended on the evaluation rate. Fixed: q = 1 - (1 - w p)^x (D-2026-12-18-1); the weight may
  have its own curve, `dlc_keeps_destination_k` and `_r0`, default None (D-2026-12-18-2);
  release 0.4.0 prepared as 0.3.0 was (D-2026-12-18-3): `pyproject.toml`, `uv.lock`,
  `.zenodo.json`, CHANGELOG 0.4.0 section (the PR line written at merge).
- Goldens are per platform (D-2026-12-18-4, Kerem: "Run on the Mac, platform-tagged goldens"):
  each paper folder holds `fingerprint-linux-x86_64.json` (the laptop's recording, the 0.3.0
  file renamed; paper-lc-logistic's restored from `origin/main`) and
  `fingerprint-darwin-arm64.json` (recorded on this Mac on the fixed code). The Mac does not
  reproduce the laptop's numbers (22 of 30 runs differ on the unchanged `main`); the test skips
  with a notice on a platform without a recording. Every paper number of the paper-lc-logistic
  revision is restated from Mac runs on 0.4.0. `docs/golden-platforms.md`.
- 0.3.0 is released: tag `v0.3.0` is at `93be6b4` (the merge of PR #46) and the GitHub release
  `odca-des 0.3.0` was published on 2026-11-09 (checked through the API on 2026-12-18). Not
  checked: that Zenodo lists 0.3.0 under concept 23117203, and that paper-odca-platoon cites
  its version DOI.

## Earlier: release 0.3.0 (2026-11-09)
- `main` is 0.3.0: `pyproject.toml`, `uv.lock`, `.zenodo.json`; CHANGELOG 0.3.0 section (PR #42
  to #45 and the release PR); D-2026-11-09-1. Tagged and released on 2026-11-09.

## Earlier: platoon formation fixes and ring m-bar count, shipped (2026-11-09)
- A member split off for its exit is not grouped again (D-2026-11-08-5); a solo vehicle joins a
  platoon next to it, `total_joins` (D-2026-11-08-6); the m-bar section count counts every lap on
  a ring (D-2026-11-08-7). Every platooning output moved: the paper_odca_platoon golden is
  re-recorded (destination splits 140 to 40, m-bar 1.477 to 1.555); the other papers' goldens and
  full-output digests are identical (`tests/output_digest.py`, 43 runs).
- Earlier, also unreleased: ring roads with exits (D-2026-11-08-1 to -4), train platooning
  (D-2026-11-05-1 to -6). Untested on a ring: vehicles longer than one cell, incidents,
  `stops_for_offramp`, demand through origins, `train_lane_changes` across cell 0.
- Releases: 0.1.0 tagged at `23bbe99` (Zenodo 10.5281/zenodo.23117204); 0.2.0 tagged at `b7ba611`
  (Zenodo 10.5281/zenodo.23923633, D-2026-11-03-1), cited by two papers under review and must not
  move; 0.3.0 merged, tag pending (D-2026-11-09-1).
- paper-odca-des and paper-lc-logistic install this package editable, so they follow `main`;
  their goldens in `tests/golden/` hold their numbers. Vehicle length is `VehicleConfig.length`,
  default 1 (D-2026-10-03-8 to -10).
**RESUME:** tag `v0.3.0` on the release PR's merge commit and publish the GitHub release
`odca-des 0.3.0`; check Zenodo, then paper-odca-platoon cites the version DOI. Still open:
A-2026-10-03-3 to -5, A-2026-11-05-1, -2.
BACKLOG: B15, B12, B1; B16 and B17 ready to promote; B3 (PyPI) last.

## NEXT STEPS (pick up here)
None ranked. A capability a paper needs is added here, off by default, with its golden
(paper-odca-des:D-2026-09-19-6).

## Infra
- Repo: `kdemirtas/odca-des` (kdemirtas, public since 2026-09-22); push with `GH_TOKEN=$(gh auth token --user kdemirtas)`.
- Python: `uv`, `.venv/`; `uv run pytest`.
- Users: `~/Papers/paper-odca-des` (switched), `paper-lc-logistic` (logistic runs switched 2026-10-03), `paper-odca-platoon` (switched 2026-11-05), `paper-odca-adaptive-platoon` (frozen copy until it switches, paper-odca-des BACKLOG B6).
- License: MIT (paper-odca-des:D-2026-09-19-10).
