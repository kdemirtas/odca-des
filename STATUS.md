# odca-des: status
> Read `PROJECT.md` first (the spec). This file = where things stand and what to do next. Entries
> older than the current wave are in `STATUS_ARCHIVE.md`. Last updated **2026-12-18**.
> **Current wave:** extraction and refactor, since 2026-09-19

> **2026-12-18: destination weight before the rate conversion, the weight's own curve, release 0.4.0 prepared. Branch `claudine/2026-12-18-194808-odca-des`, committed, not pushed: waits for Kerem's OK.**
> Kerem (via Claudine): take the paper plan's recommended option and "record your decisions and assumptions", on Reviewer 1 of paper-lc-logistic (Transportmetrica B, TTRB-2026-0848, major revision 2026-12-18): with `dlc_keeps_destination` on, the weight w = 1 - P_MLC(r, n + 1) multiplied the probability after `probability_over` had converted it, so the weighted DLC probability over one second depended on the evaluation rate (p = w = 0.5: 25.0% at one evaluation, 27.1% at two, 28.9% at ten, 29.3% in the limit). Fixed in `HumanDriver._dlc_request_probability`: q = 1 - (1 - w p)^x, 25.0% at every rate (D-2026-12-18-1; the hazard multiplier 1 - (1 - p)^(w x) not taken, 29.3% at x = 1). New option `dlc_keeps_destination_k` and `_r0`, default None = the driver's `mlc_k` and `mlc_r0` (D-2026-12-18-2, paper plan E2). Release 0.4.0 prepared as 0.3.0 was: `pyproject.toml`, `uv.lock`, `.zenodo.json`, CHANGELOG 0.4.0 section (D-2026-12-18-3).
> Proof of the fix (before the platform recordings below): `uv run pytest -n 8`: 173 passed, 3 skipped (viewer extra absent), 19 failed, all 19 the paper_odca_des and paper_odca_platoon laptop goldens that already fail on the unchanged `main` on this Mac (below). `tests/test_destination_rules.py` gains 4 tests (the 25.0% at one, two and ten evaluations from the rule; the option's defaults, its own values, validation). Full-output digests before and after the fix in one environment (`tests/output_digest.py`, 43 runs; the config lines of the two new fields are left out, as the `ring`, `missed_exit_laps` and `total_joins` entries of the 0.3.0 comparison still are, equal in both trees; the tool is committed as run): the 39 paper_odca_des and paper_odca_platoon runs identical, the 2 logistic paper_lc_logistic runs moved, its MOBIL and Gipps runs identical. paper_lc_logistic golden re-recorded; same environment, before to after the fix: human fleet 3,467 to 3,520 veh/h, delay 20.8 to 22.0 s, lane changes 2,141 to 1,985 (DLC 1,470 to 1,379, MLC 671 to 606), missed exits 9 to 6; 50% AV 4,213 to 4,147 veh/h, 11.2 to 11.9 s, 1,947 to 1,723 (DLC 1,271 to 1,121, MLC 676 to 602), missed exits 16 to 9. Against the old file: human fleet 3,453 to 3,520 veh/h, 21.4 to 22.0 s, 1,976 to 1,985 lane changes; 50% AV as above (it matched the old file before the fix). paper_odca_des and paper_odca_platoon are not re-recorded.
> Platform finding, then Kerem's decision (second instruction of the day): in this Mac's fresh venv (uv-managed CPython 3.13.18, numpy 2.5.3 from the lock) 22 of the 30 golden runs recorded on Kerem's Ubuntu laptop fail on the unchanged `main`, every human-heavy run, the 8 high-AV runs pass; the same under Python 3.10 (numpy 2.2.6), 3.11 (2.4.6) and 3.12 (2.5.3), where 29 fail. Two runs in one environment agree exactly, hash randomization is on, numpy's exponential, lognormal and normal streams are identical across the three numpy versions, GitHub `main` is `93be6b4` as here: the difference is the platform's. Kerem (via Claudine): "Run on the Mac, platform-tagged goldens" (D-2026-12-18-4, closes A-2026-12-18-3). Done: each golden folder holds `fingerprint-linux-x86_64.json` (the laptop's recording: the 0.3.0 file renamed with a `platform` block, versions `null`, A-2026-12-18-6; paper_lc_logistic's restored byte-for-byte from `origin/main`, checked with `diff`) and `fingerprint-darwin-arm64.json` (recorded on this Mac on the fixed code, Python 3.13.18, numpy 2.5.3; the paper_lc_logistic one equals the re-record above). `tests/test_golden.py` reads the recording of the platform it runs on, skips with a notice naming the recorded platforms where there is none, checks that every recording's tag matches its file name; `docs/golden-platforms.md` has the rule and how to add a platform. The laptop's architecture is x86_64 from the machine inventory (`grub-efi-amd64`). Every paper number of the paper-lc-logistic revision is restated from Mac runs on 0.4.0.
> Proof after the platform recordings: `uv run pytest -n 8` on this Mac: 195 passed, 3 skipped (viewer extra absent), 0 failed; `uv run pytest tests/test_golden.py --write-golden -p no:xdist` wrote the three Mac files, 33 passed.
> 0.3.0 is tagged (`v0.3.0` at `93be6b4`) and released on GitHub (2026-11-09); HANDOVER corrected. ⏳ Kerem's OK, then ship, tag `v0.4.0`, GitHub release, Zenodo; paper-lc-logistic reruns on `v0.4.0`.

> **2026-11-09: release 0.3.0 prepared, not yet tagged. Shipped as PR #46 (Kerem's OK 2026-11-09)**
> Kerem (via Claudine): "Release odca-des 0.3.0 and cite it": "fine". `pyproject.toml`, `uv.lock` and `.zenodo.json` say 0.3.0 (the description now names the platooning manuscript); CHANGELOG 0.3.0 section covers PR #42 to #45, and the PR #42 line now starts "PR #42:"; D-2026-11-09-1. Package code at `5e89801` equals `ef26dd4`, the commit paper-odca-platoon's runs used (they differ in CHANGELOG, HANDOVER, STATUS only).
> Proof: no number moved since PR #45. `uv run pytest -n 8` on the bumped tree: 188 passed, 3 skipped (viewer extra absent), all three goldens exact. CHANGELOG check: 45 merged PRs on GitHub, 45 `- PR #n:` lines, one each (read through the GitHub API; `changelog_check.py` itself needs `gh`, not allowed in this session).
> Kerem said OK; merged. ⏳ Tag `v0.3.0` on the merge commit, publish the GitHub release `odca-des 0.3.0`; check that Zenodo adds the version under concept 23117203 (the current webhook was re-created at 16:38 UTC on 2026-11-03, 39 min after the v0.2.0 release, and has no deliveries yet).

> **2026-11-08 (night): two platoon formation fixes and the ring m-bar count. Shipped as PR #45 (Kerem's OK 2026-11-09)**
> Kerem (via Claudine): "proactive, look into them and fix", on two findings of paper-odca-platoon's ring with exits (f3b6c62). (1) Churn, a bug: the split phase let a member go 150 cells before its exit and the formation phase of the same cycle grouped it again, every second until 100 cells (`min_shared_path`) were left, so it never got to change lanes alone; now formation and joins skip such a vehicle (D-2026-11-08-5). EMP on the ring, train lane changes off: 11.17 to 1.75 formations per platoon (the rest re-form in the exit lane). (2) Pairs from rest, a missing rule: the third car of a starting queue was still too slow at the first cycle, was left solo between two pairs, and no rule let a solo vehicle join a platoon, so it also blocked the pairs' merge; a join phase now adds a solo vehicle at the tail or the front under the formation checks (D-2026-11-08-6, `total_joins`). Blocks of 5 from rest: 24 pairs and 12 solo, now 12 platoons of 5 from t = 2 s.
> Proof: `uv run pytest -n 8` 186 passed, 3 skipped; new `tests/test_platoon_formation.py` (9, failing on main). `tests/output_digest.py` against main 22bfe81: 43 runs, the 28 of paper_odca_des and paper_lc_logistic identical, 11 of 15 paper_odca_platoon differ (every run with platoons: golden, S1 to S3, the `make_periodic` ring). paper_odca_platoon golden re-recorded, 49 of 53 values: formations 392 to 197, destination splits 140 to 40, mean platoon size 2.50 to 2.71, m-bar 1.477 to 1.555, throughput 6,160 to 6,173 veh/h, delay 6.14 to 5.05 s.
> Then a third fix (D-2026-11-08-7): the m-bar section count read 1.00 on every all-AV ring. It took each vehicle's first arrival in the section ever and dropped it when that was before the warm-up, which on a ring is always, so it counted 0 over 0 (the paper's script turns 0 into 1.0). Now every passage after the warm-up counts, once per lap, a platoon passing as one unit. All-AV ring, cap 10: 0 counted before, 6.39 against the on-road 6.43 after. Freeway counts identical in all 13 scenarios; golden unchanged; digest identical to the previous commit. `uv run pytest -n 5` 188 passed, 3 skipped.
> ⏳ Kerem: paper-odca-platoon's numbers made before this (freeway S1 to S3, demand sweep, ring runs) are of the old rule; rerun them on this code or cite the commit they ran on. Its ring m-bar must be recomputed. 0.2.0 does not move (no platooning in it).

> **2026-11-08: ring roads with exits, off by default. Shipped as PR #44**
> For paper-odca-platoon's ring runs with exits (paper-odca-platoon:D-2026-11-08-6); Kerem: "We shouldn't change the original main logic." `NetworkConfig.ring` (D-2026-11-08-1): lanes joined end to end, distances to an exit forward around the ring (`Lane.cells_ahead`, `Lane.spacing`, `Vehicle.cells_to_destination`), every ring exit an off-ramp; the platoon controller measures the same way, so a two-lane ring records destination splits. A missed ring exit: at most `missed_exit_laps` more laps (default 1), then the next exit ahead (D-2026-11-08-2, Kerem's correction of A-2026-11-08-1); A-2 and A-3 accepted (D-2026-11-08-3, D-2026-11-08-4).
> Proof: `uv run pytest -n 4` 177 passed, 3 skipped, goldens exact; `tests/test_ring.py` 13. New `tests/output_digest.py` on main's code and the branch: 43 runs, 36,964 vehicles, 20,071,825 trajectory records, identical; only the config echo gains `ring: false` and `missed_exit_laps: 1`.
> ⏳ Release number is Kerem's call (0.2.0 does not move).

> **2026-11-05: train platooning added, off by default; paper-odca-platoon switched over. Branch `claudine/2026-11-05-platoon-loop`, not yet shipped.**
> `odca.platoon` (D-2026-11-05-1): `PlatoonConfig` on `ControllerConfig.platoon` (None by default), `PlatoonDriver`, `PlatoonController`, `PlatoonStatistics`, section-count m-bar (D-2026-11-05-5). Ported from paper-odca-platoon's frozen copy with the critic's bug fixes against the paper's Section 4 (D-2026-11-05-3): front leader, no vehicle inside a train, close-up to adjacent cells, release 0 for every member but the tail, a member leaves at its own destination, three departure counters, time-averaged sizes. Whole-train lane changes behind `train_lane_changes`, off by default, on in the paper (D-2026-11-05-4). Core hooks: `Driver.release_tau`, `AutonomousController.driver_for`, `Vehicle.direction_reason`, `Simulation.seed_platoons`, `SimulationResult.platoons`.
> Measures (D-2026-11-05-5): m-bar and alpha as section counts per lane (`section_counts`, `pooled`); formations logged by size and destinations; train lane-change attempts and grants per size.
> New golden `tests/golden/paper_odca_platoon/` (S3_dcp_70av seed 42 quick, D-2026-11-05-2); `tests/test_platoon.py` 34 tests.
> Proof of neutrality: `uv run pytest -n 10`: 161 passed, 3 skipped (viewer extra absent); the paper_odca_des and paper_lc_logistic fingerprint files are untouched and their 29 runs match exactly.
> Kerem chose option B of critic item M3-2 ("B, but leave the run for sometime else"): a whole-train lane change must move no member away from its exit lane, refusals counted by reason (D-2026-11-05-6). The paper_odca_platoon golden is re-recorded (throughput 6,100 to 6,160 veh/h, delay 5.62 to 6.14 s, m-bar 1.440 to 1.477); the other two goldens stay exact. `tests/test_platoon.py` 37 tests.
> ⏳ My calls A-2026-11-05-1 (gap closing by the leader easing off by Δv) and -2 (only the tail keeps tau) are open for Kerem.

> **2026-11-03: release 0.2.0 prepared, not yet tagged. Shipped as PR #41**
> Kerem (via Claudine): both papers run current `main`, so they cite 0.2.0, not 0.1.0. `pyproject.toml`, `uv.lock` and the new `.zenodo.json` (the 0.1.0 record's hand-edited metadata) say 0.2.0; CHANGELOG has the 0.2.0 section; D-2026-11-03-1.
> Proof: no number moved. `uv run pytest -n 12` on the bumped tree: 126 passed, 3 skipped (viewer extra absent), including all 29 golden runs (25 paper-odca-des, 4 paper-lc-logistic) exact. The paper-odca-des fingerprint file is byte-identical to `v0.1.0`.
> Kerem said OK; merged. ⏳ Tag `v0.2.0` on the merge commit and publish the GitHub release (not done in this session); the Zenodo GitHub link (confirmed by Kerem as what minted 0.1.0) adds the new version under concept 23117203. Both papers then cite the 0.2.0 version DOI.

> **2026-10-04: two open assumptions accepted. Shipped as PR #40.**
> Kerem, in the paper-lc-logistic session: "all assumptions ok". A-2026-10-03-1 (the lane-change log is always written, a lateral request needs a reason) and A-2026-10-03-2 (the driver class follows the lane-change config type) leave `ASSUMPTIONS.md`; D-2026-10-04-1 records it. Docs only. A-2026-10-03-3 to -5 (vehicle length) belong to another session and stay open.

> **2026-10-03 (last): a vehicle holds as many cells as its length (N1, T1). Shipped as PR #39.**
> `VehicleConfig.length`, whole cells, default 1 (D-2026-10-03-8). The front takes the next cell, the rear cell is the one given up, the body follows the front through a lane change. Car following and the front gap of a lane change are measured to the leader's rearmost cell in the follower's lane (`Vehicle.cells_behind_front_in`).
> Kerem accepted A-2026-10-03-6 as D-2026-10-03-9: no second lane change while the body is in two lanes; at the exit the body drives out behind the front.
> Review found a deadlock: a long vehicle held at its off-ramp stop line with its body in two lanes. Kerem chose to refuse length above 1 with `stops_for_offramp` on (D-2026-10-03-10, BACKLOG B17).
> Proof: no number moved. `tests/test_golden.py` 29 passed, both papers' fingerprints exact at length 1; the rest 97 passed, 3 skipped (viewer extra absent in the worktree venv); `tests/test_vehicle_length.py` 9 tests.
> ⏳ A-2026-10-03-3 to -5 open. Untested at length above 1: ring road, lane-change patience failure, lateral escape, autonomous drivers, a vehicle that reaches its destination before its full length is on the road.

> **2026-10-03 (later): docs caught up, backlog trimmed, multi-cell vehicles designed. Shipped as PR #38.**
> Docs only, no code. Drift repaired: the tag `v0.1.0` is at `23bbe99` with Zenodo DOI 10.5281/zenodo.23117204, the release rule is D-2026-10-02-6, PR #28 and #29 have their entry below, CHANGELOG gains PR #29 and a `0.1.0` heading.
> Backlog: Kerem dropped B5 to B9 and B14 (marker rows kept); B1, B2, B3, B12, B13, B15 stay, B3 (PyPI) last; every row has a T id.
> Design: one `main` (D-2026-10-03-7). A vehicle holds as many cells as its length, the body follows the front through a lane change, length on the two vehicle configs (D-2026-10-03-8, ideas I1 and I3). My own calls are open: A-2026-10-03-3 to -5. Mixed fleet parked as B16.
> `uv run pytest -n 12` on `a22ce6f`: 120 passed.
> ⏳ N1 (T1): build it, every golden unchanged at length 1. B15's 1,350 veh/h was measured under the replaced rule D-2026-10-02-4 and is not remeasured.

> **2026-10-03: two destination rules, off by default. Shipped as PR #34.**
> For paper-lc-logistic (Kerem: "Fix both"). `dlc_keeps_destination` (D-2026-10-03-5): a discretionary change away from the destination lane is weighed by 1 - P_MLC(r, n + 1). `stops_for_offramp` (D-2026-10-03-6): a vehicle outside its exit lane stops ahead of its off-ramp and waits for a gap. Short runs of that paper, seed 42: off-ramp vehicles that missed their ramp 9.3% to 0.0% (human fleet), 16.7% to 0.0% (automated).
> The paper-lc-logistic golden is re-recorded with both on; paper-odca-des's golden is unchanged, so that paper needs no rerun.

> **2026-10-03: golden copy of paper-lc-logistic's `scenarios.py` synced. Shipped as PR #33.**
> That paper's runner work changed `scenarios.py` (`model_config` accepts a human-driver override for any model); the copy here follows. No fingerprint moved: its 4 golden runs passed.

> **2026-10-03: the rate rule is selectable. Shipped as PR #32.**
> `rate_rule` on the logistic lane-change config: `distance` (default, unchanged), `second`, `evaluation` (D-2026-10-03-4), for paper-lc-logistic's rate-rule experiment. Every golden unchanged, full suite 113 passed, 3 skipped; `tests/test_rate_rule.py` added.
> ⏳ Pending: nothing from that paper is waiting here now; BACKLOG B13 (`dlc_requires_advantage`) still waits on the two platoon papers.

> **2026-10-03: the lane-change model in the config picks the human driver class. Shipped as PR #31.**
> `HumanDriver.class_for` and `lane_change_config` (D-2026-10-03-3, made unattended, A-2026-10-03-2 open); `VehicleFactory` uses it. The paper-lc-logistic golden gains a MOBIL and a Gipps run, whose drivers live in that paper's `code/models/` (copied into the golden folder).
> Proof: every earlier fingerprint unchanged; full suite 109 passed, 3 skipped.
> ⏳ Pending from that paper: the rate-rule options (paper-lc-logistic:D-2026-10-03-5).

> **2026-10-03: lane-change log and the paper-lc-logistic golden. Shipped as PR #30.**
> `Vehicle.lane_changes` records every lane change with its reason (`LaneChangeRecord`, `LaneChangeReason`); `request_direction` refuses a lateral direction without one (D-2026-10-03-1, made unattended, A-2026-10-03-1 open).
> New golden `tests/golden/paper_lc_logistic/`: two seed-42 runs, human-driven and 50% AVs (D-2026-10-03-2). It passed twice in separate processes; the paper_odca_des fingerprint did not move.
> ⏳ Pending: that paper's MOBIL and Gipps runs join the golden when it moves them onto the package (driver-class selection, paper-lc-logistic A-2026-10-03-2); the rate-rule options (paper-lc-logistic:D-2026-10-03-5).

## TL;DR
Shared ODCA simulator, extracted from paper-odca-des 2026-09-19, public since 2026-09-22. Refactor
N2 to N8 shipped 2026-09-19 and every assumption row is closed (D-2026-09-20-6 to -19).
paper-odca-des runs with `dlc_requires_advantage` on (D-2026-09-22-1, -3). On 2026-10-02 the
contract was retrofitted to the code (PR #24). The cell release rule changed twice: D-2026-10-02-4
(PR #25) was replaced by D-2026-10-02-6 (PR #28, merged 2026-10-03), under which a cell unlocks tau
after its vehicle takes the next one and the follower's arrival waits until that vehicle has left.
paper-odca-des reran its 124 jobs under that rule (0 failed) and cites the result as `v0.1.0`, tagged
at `23bbe99`, Zenodo DOI 10.5281/zenodo.23117204. paper-lc-logistic's logistic runs switched over
on 2026-10-03 (PR #30 to #34). The retrofit list is empty; open work is BACKLOG.

## Current numbers
Goldens: paper_odca_des 24 quick runs (S1-S4 and bottleneck, seeds 1-3). Last re-recorded
under D-2026-10-02-6 (PR #28), 350 of 508 values moved; before that on 2026-10-02 under
D-2026-10-02-4, 348 of 504, and on 2026-09-22 for `num_never_entered` (D-2026-09-22-2) and for
`dlc_requires_advantage` on (D-2026-09-22-3). paper_lc_logistic 4 runs (PR #30, #31), re-recorded
with both destination rules on (PR #34).
`uv run pytest -n 12` on 2026-10-03, on `a22ce6f`: 120 passed.


## 2026-10-03: the arrival-wait rule, the tag and the name. Shipped as PR #28 and PR #29
- PR #28 (D-2026-10-02-6, replaces D-2026-10-02-4): the lock opens tau after the next cell is
  taken, and `_wait_until_left` holds a vehicle at the boundary of a cell it has locked while
  another is still in it (in `_advance_to` and at origin placement). At equal speeds the wait is
  zero, so tau + d / v holds at every speed.
- Why D-2026-10-02-4 went: it lengthened every steady headway below 1/tau and lowered the ring
  road's congested branch by about 19%. Ring road at 100 veh/km: 0.99 of the triangle against 0.81.
- Golden re-recorded: 350 of 508 values move. 0 overlaps in 12 quick golden runs (3.6 million
  passages). 105 tests pass, one new (two vehicles at 0.2 cells/s keep tau + d / v exactly).
- Tag `v0.1.0` moved to `23bbe99`, the merge of PR #28: the version the ODCA-DES manuscript cites
  at revision 4. Zenodo DOI 10.5281/zenodo.23117204 (recorded in paper-odca-des's HANDOVER).
- PR #29: `LICENSE` and `pyproject.toml` spell the name Demirtaş (paper-odca-des:D-2026-10-03-3).
  Metadata only; no code or golden moves.
- paper-odca-des reran its 124 jobs under the rule, 0 failed (its session 40).

## 2026-10-02 (last of the day): vehicle ids per run, two text fixes; the retrofit list is empty. Shipped as PR #27
- `VehicleFactory` numbers its vehicles from 0; the class-level `Vehicle._id_counter` and its
  reset in `Simulation.__init__` are gone. A vehicle built by hand has id `None`. Test: two
  simulations built side by side count 0, 1 each. Golden unchanged.
- paper-odca-des: four scripts lose the line that reset the class counter; none reads an id.
- Text: the `vehicle.py` docstring no longer says "react now"; the golden's `simulation.yaml`
  writes the paper's decision id with the colon.
- Found while shipping the paper side: tag `v0.1.0` is at `66b6a72`, before
  `dlc_requires_advantage`, so it cannot run paper-odca-des, whose numbers came from `9a3897b`.
- ⏳ Kerem: the paper's release-rule decision and the tag (paper-odca-des AGENDA).

## 2026-10-02 (later): one YAML conversion, and `edie_fd_points` on a region type. Shipped as PR #26
- NEXT 1: `odca.params.to_yaml` is the one way a config becomes YAML; `ConfigMixin.save_config`
  and `SimulationResult.config_yaml` call it and `simulation/` no longer imports omegaconf.
- NEXT 2: `edie_fd_points(vehicles, region, interval)` takes a `SpaceTimeRegion` (first cell,
  end cell, start time, end time, lanes), D-2026-10-02-5. The old and the new call return
  identical lists on an S1 quick run (150 s, cells 100 to 300, six points). The three callers
  in paper-odca-des are edited there in the same pass.
- No number moved; the golden is untouched.
- ⏳ paper-odca-des still has to rerun its 124 jobs under D-2026-10-02-4.

## 2026-10-02 (last): strict JSON reader, look_behind, and no release under a vehicle. Shipped as PR #25
- NEXT 1: `RunRecord.from_json` requires all seven keys and `read_runs` names the file
  (D-2026-10-02-3). The 180 per-seed files of paper-odca-des still load.
- NEXT 2: `Driver.accepts_gap` scans backward with `look_behind` (D-2026-10-02-2). Golden
  unchanged by it, the two ranges being equal.
- NEXT 3 found invariant 1 broken: a cell's lock opened tau after the next cell was taken, so a
  vehicle crossing slower than 1/tau was joined in its cell by the one behind, 2,896 of 7,415,365
  passages in the 24 golden runs. Kerem chose the narrow fix: the lock is not released while the
  vehicle is still in the cell (D-2026-10-02-4, `docs/cell-overlap.md`). `cells_locked` reads the
  release the same way. `tests/test_invariants.py`, three tests.
- Golden re-recorded: 348 of 504 values moved, no consistent direction (S1 throughput 3,204 to
  3,107 veh/h, delay 24.4 to 23.6 s; BN_0av 2,418 to 2,462, 74.4 to 73.0).
- `uv run pytest`: 99 passed, 3 skipped (viewer extra absent in the worktree venv).
- ⏳ paper-odca-des reruns its 124 jobs. BACKLOG B15: a saturated lane carries about 1,350 veh/h
  against a floor of 2,127, unexplained.

## 2026-10-02: the architecture contract retrofitted to the code. Shipped as PR #24
- `/architect` retrofit: the code read against `ARCHITECTURE.md`, which was last written on
  2026-09-20, before the three decisions of 2026-09-22. All ten module boundaries match their
  imports; no violated boundary.
- Three rows now carry `drift:`: `RunRecord.from_json` fills a missing key (`hdv_action_interval`
  as 1.0) though the doc called the reader strict; `Driver.accepts_gap` scans backward with
  `look_ahead` and nothing reads `look_behind`; `simulation/result.py` imports omegaconf itself.
- Kerem decided three things: `dlc_requires_advantage` is deleted at the last paper's switch-over
  (D-2026-10-02-1, BACKLOG B13), the rear gap scan reads `look_behind` (D-2026-10-02-2), the
  per-seed JSON reader is strict (D-2026-10-02-3). D-2026-09-22-1 had a table row and no body;
  one is written from the row and PR #21.
- HANDOVER NEXT holds seven ranked, behaviour-neutral items. BACKLOG B14: a typed owner for the
  cell lock.
- Docs only. `uv run pytest` on main: 90 passed, the 24 golden runs matching exactly.
- ⏳ The TL;DR and Current numbers above, and `PROJECT.md`, still describe 2026-09-20.

## 2026-09-20 (last): bounded acceleration built, measured and rejected
- Kerem asked for the PhD's acceleration bound back, then withdrew it on the sounder argument:
  "adding acceleration without deceleration is not sound". The model stays first order
  (D-2026-09-20-20). Nothing shipped; this entry and the decision are the whole trace.
- Why the deceleration half had to go first: Newell's spacing rule already prescribes up to
  1.5 cells/s^2 (11.3 m/s^2) of braking when a free-flowing vehicle meets a stopped queue nine
  cells ahead, three times the 0.5 that was being proposed. A bound there does not soften the
  braking, it contradicts the rule, and the resource protocol stops the vehicle anyway.
- Measured, S1 seed 1, accel 0.4 with decel 0.5 against unbounded: completed trips 5,389 to 4,057
  (-24.7%), origin wait 77.7 s to 426.3 s, cells held 4.08 to 5.06. Delay and travel time fell only
  because a quarter of the demand never got in. That is a capacity collapse, not an improvement.
- Then the acceleration half: consistent with the spacing rule, which only sets a ceiling, but not
  consistent as a vehicle, since the same car would brake at 11 m/s^2 and accelerate at 3.
- Worth keeping in mind: the model's deceleration is already smooth with no second-order term,
  because a leader constrains it. The paradigm figure's last vehicle slides 5.02, 3.53, 1.99, 1.86,
  2.02 to the posted 2.00 over 14 cells. The only step is a vehicle leaving the zone onto a clear
  road, where nothing is ahead to constrain it.

## 2026-09-20: the NaSch baseline can post a speed limit on a cell
- `NaSchConfig.cell_v_max`, a per-cell integer limit, `None` by default (D-2026-09-20-19). Set, R1
  accelerates only to what the cells the vehicle would cross this step allow, so no vehicle crosses
  a cell faster than that cell posts. That is the rule ODCA's `Cell.speed_limit` already follows,
  so a posted zone now means the same thing in both models.
- Why: paper-odca-des needed both models in one scenario for `fig:paradigm`, a platoon that
  accelerates, slows at a zone and accelerates again with its followers repeating the move
  (paper-odca-des:D-2026-09-20-12). Kerem chose the mechanism from three offered.
- `tests/test_nasch.py`, new and the first tests the baseline has ever had: the field unset leaves
  the classical rules alone, no vehicle exceeds the posted limit of the cell it is in, a vehicle two
  cells before the zone at speed 5 enters it at 2 rather than overshooting, and a limit of the wrong
  length is refused.
- Golden: unchanged, nothing re-recorded. The capability is off by default, which is what the
  default-path test asserts directly.
- Citation format swept at putdown: seven places wrote a paper-odca-des decision id with a space
  (`paper-odca-des D-2026-09-19-6`) instead of the colon the convention requires. All are now
  `paper-odca-des:D-...` in HANDOVER, PROJECT, STATUS and BACKLOG, and the drift scan's
  unknown-decision count is zero. `DECISIONS.md` bodies were left alone: they are not edited after
  the fact, and their ids resolve locally anyway.

## 2026-09-20: every assumption row closed
- The remaining six rows walked with Kerem, all accepted: the autonomous names, `vehicle.kind` and
  one `VehicleFactory` (D-2026-09-20-13); the typed `SimulationResult` (-14); the `odca.experiment`
  kit with `mean_ci95` as the one interval (-15); the viewers on a result, with the time-space
  diagram joining records by lane instead of at a 2 s gap (-16); an occupied or locked target cell
  counted as a refused gap (-17); neighbour links set when the road is built (-18).
- `ASSUMPTIONS.md` is empty. Every call made during the extraction and the refactor has now been
  put to Kerem and recorded: D-2026-09-20-1 to -18, thirteen of them closing an `A-` row today.
- Docs only, no code touched: golden and tests stand as PR #16 left them, 24 runs and 86 tests.
- Correction carried into both resume blocks: the open rows never included the discretionary
  lane-change rate. That question is a paper-odca-des `AGENDA.md` decision, with the measured
  options in `docs/lane-change-rate.md` here.
- Open here: BACKLOG only. B7 to B9 (the code review's speed and memory items) and B12 (whether the
  lane-change patience timeout is reachable, found when the counter was split this morning).

## 2026-09-20 (assumptions walked with Kerem, lane-change failures counted apart)
- Seven assumption rows closed with Kerem, all accepted: readable origin and destination names
  (D-2026-09-20-6), the any-lane `end` kept for the lane-drop, incident and scalability runs (-7),
  the wrong end lane counted as a missed exit (-8), the exposure references as one free-flow
  driver-second (-9), exposure starting at the first evaluation with no banking through the DLC
  cooldown (-10), the old `Vehicle` constants as `VehicleConfig` and `DriverConfig` fields (-11),
  and the vehicle-driver link with its counter split (-12). Six rows left.
- Kerem's one correction, on the last row: `lc_failures` is now two stored counters,
  `lc_patience_failures` (the vehicle's: a lateral request that ran out of patience) and
  `gap_rejections` (the driver's: a target cell judged unsafe). `Vehicle.count_lc_failures` is
  renamed `count_lc_patience_failures`; `lc_failures` survives as a derived property for the run
  log. Per-seed JSON now carries the two keys instead of the one.
- Golden re-recorded under D-2026-09-20-12: 24 runs, every stat and every other counter identical,
  and the two new keys sum to the old `lc_failures` in all 24, so nothing moved. 86 tests pass.
- What the split shows: patience failures are 0 in all 24 golden runs and all 306,335 failures are
  refused gaps, because `accepts_gap` refuses an occupied or locked cell before the request is made,
  leaving the patience timeout reachable only in a same-instant race. Parked as BACKLOG B12.
- Docs: `ARCHITECTURE.md` gains `rng` on the `odca/entity/` row (`DriverStreams.spawn`,
  `TraitSampler.spawn` always imported it) and names the counter split on the `RunCounters` row.
  `/fix-drift` repaired the STATUS header date, the TL;DR, the Current numbers line, a bare
  `paper-odca-des:D-2026-09-19-6` in HANDOVER and a `Cited by` still naming `av_controller.py`.
- Numbers in paper-odca-des do not move: its 124 result files keep the old key until its pending
  rerun regenerates them, and its manuscript quotes no lane-change failure count.

## 2026-09-20 (later): occupancy reported beside density
- Every trajectory record now carries T_acq beside T_arr, the protocol's own two stamps, so lock
  time, queueing time and crossing time are all readable from the trajectory (Kerem: "creating
  everything from trajectories should be fine"). `summary_statistics` gained `avg_cells_held`,
  `avg_origin_wait` and `num_never_entered` (D-2026-09-20-5, closing A-2026-09-19-4 and BACKLOG B10).
- Measured, 1,200 s run, seed 42: S1 holds 5.23 cells per vehicle against the one it is labelled in,
  S4 4.89; S1 origin wait 18.9 s with 117 of 2,330 never admitted, S4 0.7 s with none.
- The trajectory reading agrees with exact in-vehicle bookkeeping to 0.15% (the endpoint cells are
  the difference), so the bookkeeping was deleted rather than kept.
- Golden re-recorded: three keys added, zero values moved, 24 runs, 86/86 tests.
- ⏳ The manuscript cannot quote any of it until a rerun regenerates the per-seed files.

## 2026-09-20: free flow is per vehicle and per cell
- `v_f(n, c) = min(v_max(n), v_lim(c))` replaces `v_max(n)` as the reference in `delay`; every
  trajectory record carries it as `v_free` (D-2026-09-20-3, Kerem corrected A-2026-09-19-3). A cell
  driven at a posted limit no longer counts as delay; a work zone changes the free-flow trip time
  instead. The manuscript's Eq. free_flow_speed and Eq. delay say the same.
- No number moved: every cell in every scenario of paper-odca-des posts 5.2 cells/s and both vehicle
  types have `v_max` 5.2. Golden 24/24 exact, 85 tests pass (`tests/test_delay.py` new).
- Found on the way and then fixed (D-2026-09-20-4, Kerem: "Fix the thing work-zone test revealede.
  Fix B11 too."): a limit change used to take effect one cell late at both ends of a zone, 0.577 s
  either way, which per-cell clipping reported as delay. The driver now picks the speed again on
  arriving in a cell whose limit differs, before that cell is crossed; `react_now` and the driver
  interrupt are gone. Golden 24/24 exact, 86/86 tests, no scenario here has a varying limit.

## 2026-09-19 (N8): neutral speed-ups from the code review
- Cell neighbour links and occupant as plain slots set at build time, `Lane.make_periodic`, per-lane closed-cell count, exited AVs pruned from the controller, dead code removed (D-2026-09-19-35, assumption A-19). Non-neutral review items parked as BACKLOG B7 to B9; the review's correctness items were fixed earlier (D-2026-09-19-11 to -20).
- Proof: golden 24/24 exact; paper ring-road FD points byte-identical against main; `tests/test_infrastructure.py`; 83 tests. Wall time (300 s quick, best of 3): S1 7.40 to 7.17 s, S3 10.34 to 8.90 s. Review: conformance 1 (`Cell` type hint imported `entity`, removed), correctness 0.
- The paper's `diagnose_fd_capacity.py` must use `lane.make_periodic()` with this change (paper N10).

## 2026-09-19 (N7): viewers in the package
- `odca.viewer` (snapshots, matplotlib animation and time-space diagram, pygame playback), each from a `SimulationResult` (D-2026-09-19-34, assumption A-17). The paper's `visualize.py` and `animate.py` are thin CLIs.
- Proof: headless render of all three from an S1 run; `tests/test_viewer.py`; 80 tests. Review: conformance 0; correctness 2 (time window checked one end only, no pygame test), fixed.

## 2026-09-19 (N6): experiment kit
- `odca.experiment` (run records, strict per-seed JSON, aggregation) and `odca.analysis.mean_ci95` (D-2026-09-19-33, assumption A-16). The paper's two runners and `aggregate_multiseed.py` use it; their three t-table copies are gone.
- Proof: the five aggregate CSVs rebuilt from 69 existing per-seed JSONs are byte-identical; rewired runners reproduce golden stats and counters; `run_once` tested; 76 tests. Review: correctness 2 (untested `run_once`, undocumented run-only wall time), conformance 1 (runner default folder, fixed in the paper); all addressed.

## 2026-09-19 (N5): typed run result
- `Simulation.run()` returns `SimulationResult` (config, vehicles, generated count, `RunCounters`), `odca/simulation/result.py` (D-2026-09-19-32, assumption A-15). Golden exact; 68 tests; paper runners moved to attributes in the same pass.

## 2026-09-19 (N4b): one lane-change request, one lane change
- `Vehicle._advance_to` uses up the request after a lateral move (D-2026-09-19-31); test `test_one_request_makes_one_lane_change` (2 changes from one request before).
- Golden re-recorded, every run moved. Lane changes per km, delay (s), throughput (veh/h), missed exits, before to after:

| run | lc/km | delay | throughput | missed |
|---|---|---|---|---|
| S1 seed 1 | 4.98 to 1.81 | 30.6 to 22.8 | 2880 to 3080 | 57 to 38 |
| S1 seed 2 | 4.77 to 1.89 | 26.8 to 24.2 | 2867 to 3067 | 45 to 30 |
| S2 seed 1 | 4.10 to 1.40 | 26.4 to 18.1 | 3147 to 3387 | 36 to 25 |
| S3 seed 1 | 3.18 to 1.09 | 19.3 to 11.9 | 3547 to 3667 | 35 to 14 |
| S4 seed 1 | 2.09 to 0.65 | 9.4 to 6.3 | 3787 to 4027 | 27 to 13 |
| BN 0% AV seed 1 | 1.07 to 0.94 | 80.7 to 84.4 | 2460 to 2393 | 0 to 0 |
| BN 70% AV seed 1 | 0.42 to 0.34 | 4.8 to 6.1 | 3547 to 3540 | 0 to 0 |

- Not all one way: with no AVs the bottleneck delay rises on seeds 1 and 3 (80.7 to 84.4 s, 67.5 to 69.9 s) and falls on seed 2 (69.1 to 66.7 s); a vehicle leaving the closed lane now needs one decision per lane change. Review (correctness): also noted that a DLC can take the next decision of a vehicle still short of its exit lane, part of the open DLC question below.
- ⏳ S1 still makes about 2.3 lane changes per vehicle-km, 45% away from the needed lane, from the zero-advantage DLC rate; two candidate rules measured in `docs/lane-change-rate.md`, Kerem decides.

## 2026-09-19 (N4): driver split from the vehicle
- `Vehicle(env, cfg, driver, origin_cell, destination)` keeps the physical side; `Driver`, `HumanDriver` (own process), `AutonomousDriver` (registers with `AutonomousController`, renamed from `AVController`) hold the decisions; `VehicleFactory` builds every vehicle; `HDV`, `AV`, `VehicleType`, `config_kwargs` gone; the seven class constants are config fields with the same defaults (D-2026-09-19-30, assumptions A-12 to A-14 made unattended).
- Proof: golden 24/24 exact; paper demand sweep, ring-road FD and car-following scripts byte-identical old against new; 66 tests. Review: correctness 0 findings, conformance 2 em-dashes (fixed).
- `validate` now accepts whole numbers in float tables (a demand of `400` was refused).
- ⏳ Found while plotting the demo: a lane-change request persists after the change, so one decision makes several lane changes in a row (S1: 3.9 lane changes per vehicle-km, half away from the needed lane). Fixed next as its own PR (golden moves). The zero-advantage DLC rate (0.047/s) is the rest of the excess; left to Kerem (AGENDA-style open question in `docs/lane-change-rate.md`).

## 2026-09-19 (night): N3 one trait sampler
- `odca/entity/driver.py`: `DriverTraits` and `TraitSampler`, the only copy of the driver
  heterogeneity rule (was in generator, engine and two paper scripts); clip ranges are now
  `HumanDriverConfig` fields. Proof: golden exact, 63/63; the paper's old copy and the sampler give
  2000 identical draws on the same seeds.

## 2026-09-19 (later): N2 configs, YAML, named places, OD demand, endpoint cells, incidents
- **N2 done** (D-2026-09-19-23): `odca/params.py` holds every config schema (frozen, slotted
  dataclasses) and `ConfigMixin`; `validate` checks types, unknown keys and missing values and
  builds bottom-up; nothing in `odca` imports a paper's `config`. Lane-change configs are a
  family picked by `model:` (Kerem's `BaseLaneChangeConfig` / `LogisticLaneChangeConfig`).
- **YAML** (D-2026-09-19-25): package defaults in `odca/configs/`, scenarios in the paper;
  file references, `odca://`, `_base_` overrides at any depth.
- **Demand and places** (D-2026-09-19-26, dissertation 4.1): the network declares named origins
  and destinations (one end per lane); demand is veh/h per named pair, one generator per pair.
  S1 spreads end traffic over the four lane ends. Every golden run moved (seed 1 S1: lane
  changes per km 2.09 -> 4.98, delay 29.1 -> 30.6 s, throughput 3130 -> 2880 veh/h).
- **Endpoint cells** (D-2026-09-19-27): `OriginCell`, `DestinationCell`; transparent unless
  limited (golden exact), then capped at 3600 / (tau + 1/v) veh/h per lane.
- **Incidents** (D-2026-09-19-28): `IncidentConfig` in `SimConfig.incidents`; overlapping
  incidents stack and every cell returns to its own state.
- **Review**: correctness found a missed off-ramp keeping the old lane, overlapping incidents
  corrupting each other, a speed limit of 0 crashing, and a test that proved nothing; all fixed
  with tests. Conformance: HDV/AV inits at 9 parameters, left to N4 (they are removed there).
- Proof: `uv run pytest` 59/59, golden 24/24; gate WARN (long inits, N4).
- A-2026-09-19-8 accepted -> D-2026-09-19-29. Open: A-1 to A-7, A-9 to A-11.

## 2026-09-19: extraction, bug fixes, lane-change rate, refactor design
- **Created** from paper-odca-des `code/odca/` with its history (git filter-repo); paper-odca-des
  depends on it editable. First move byte-identical: golden 24/24 exact from both sides.
- **Bug fixes** (Kerem: fix every bug, paper is the spec), each a decision: exit lane any lane at
  the segment end (D-2026-09-19-11); one position-change point `_on_cell_change` at arrival, lock unchanged
  (D-2026-09-19-12); lane-change safety rejects occupied or locked cells (D-2026-09-19-13); summary window by exit time
  (D-2026-09-19-14); per-cell delay (D-2026-09-19-15); one exit path, missed off-ramps retargeted and counted, lateral
  race fixed (D-2026-09-19-17); lane changes counted on grant, cooldown for DLC only (D-2026-09-19-18); AVs act at the
  controller rate, initial vehicles follow the AV share (D-2026-09-19-19); measurement fixes, SimPy event
  count, all speed evaluations, lane changes per km over distance driven, space-mean speed (D-2026-09-19-20).
  Golden re-recorded after each; every run moved. S1 seed 1 now reports about 2.25M SimPy events
  (the old counter summed about 57k), so the paper's event and scalability claims need restating.
- **Lane-change rate** (D-2026-09-19-22, Kerem chose "MLC per distance, DLC per second"): q = 1-(1-p)^x, x =
  cells driven / 5.2 (MLC) or seconds (DLC); `odca/models/lane_changing/rate.py`. Where half the
  vehicles have attempted the MLC: 0.60 in every case (was 0.85 for AVs, 0.60 free-flow HDVs).
  Golden, seed 1 old -> new: S1 lane changes 231 -> 235, delay 30.8 -> 29.1 s; S4 delay 9.08 ->
  10.4 s; bottleneck 0% AV delay 69 -> 74.5 s. Write-up `docs/lane-change-rate.md`, including the
  finding that DLC fires at p = 0.047/s with no speed advantage (for paper-lc-logistic).
- **Refactor design** (`/architect`): one config per class with `ConfigMixin`, schemas in
  `odca/params.py`, omegaconf only at the run boundary (D-2026-09-19-23; a DictConfig read measured about 250
  times slower than a dataclass slot); Driver split from Vehicle with the two-way link contract
  Kerem agreed (D-2026-09-19-24). `docs/config-and-driver-design.md`. BACKLOG B5 (segment controllers, a model
  feature), B6 (own event loop instead of SimPy, v2).
- Assumptions open: 14 rows in `ASSUMPTIONS.md`; A-2026-09-19-1 closed 2026-09-20 as D-2026-09-20-1,
  A-2026-09-19-2 as D-2026-09-20-2 (origin wait reported separately once a rerun can carry it, BACKLOG B10),
  A-2026-09-19-3 corrected as D-2026-09-20-3 (free flow per vehicle and per cell).
- ⏳ Gate WARN: `params` (long inits), closed by N4.

## How to run
`uv run pytest` (add `-n 12` for parallel; `--write-golden` re-records, only under a decision)
