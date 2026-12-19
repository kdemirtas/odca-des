# CHANGELOG: odca-des
> One line per merged PR, newest version first, written by `/putdown` at merge time from the PR
> title and number. A version is a tagged odca-des release (a paper records the tag it ran on at submission). Unreleased work sits under `## Unreleased`
> until a version is cut.

## Unreleased
- PR #48: Sync the golden copy of paper-lc-logistic's model files: destination_guard switch, default on (2026-12-19)
- Golden: the copy of paper-lc-logistic's `models/mobil.py`, `models/gipps_lc.py` and
  `models/neighbours.py` under `tests/golden/paper_lc_logistic/` is brought level with that
  paper's main (its revision 3): the MOBIL and Gipps baselines gain a `destination_guard` switch,
  default on, the old behaviour, so no golden moved (2026-12-19; the PR line is written at merge)

## 0.4.0 (tag `v0.4.0` on the merge of the release PR, D-2026-12-18-3)
- PR #47: Destination weight before the rate conversion, platform-tagged goldens, release 0.4.0 (D-2026-12-18-1 to -4) (2026-12-18)

### What changed since 0.3.0
As a user of the package sees it. The paper-odca-des and paper-odca-platoon goldens recorded
under 0.2.0 and 0.3.0 still pass unchanged (full-output digests identical before and after over
their 39 runs, `tests/output_digest.py`); the paper-lc-logistic golden moved with the fix and
was re-recorded.
- Fix: with `dlc_keeps_destination` on, the destination weight 1 - P_MLC(r, n + 1) now multiplies
  the discretionary curve's per-second probability before the rate rule converts it over the
  exposure, q = 1 - (1 - w p)^x. The weighted probability over a stretch of exposure no longer
  depends on how often the driver evaluates (it gave 25.0%, 27.1% and 28.9% over one second at
  one, two and ten evaluations with p = w = 0.5; now 25.0% at every rate), found by Reviewer 1 of
  paper-lc-logistic (D-2026-12-18-1, `docs/lane-change-rate.md`).
- The weight may have its own logistic curve: `dlc_keeps_destination_k` and
  `dlc_keeps_destination_r0` on the logistic lane-change config, default None, the driver's own
  `mlc_k` and `mlc_r0` (D-2026-12-18-2).
- Golden recordings are per platform: `tests/golden/<paper>/fingerprint-<system>-<machine>.json`,
  each naming its platform, Python and numpy; the golden test reads the recording of the platform
  it runs on and skips with a notice where there is none (D-2026-12-18-4,
  `docs/golden-platforms.md`). The laptop recordings (`linux-x86_64`) are the 0.3.0 files
  renamed; all three papers gain a Mac recording (`darwin-arm64`).
- The paper-lc-logistic golden is re-recorded under the fix on the Mac
  (`fingerprint-darwin-arm64.json`); its laptop recording is the one of 0.3.0 and is not
  reproduced by the fixed code.

## 0.3.0 (tag `v0.3.0` on the merge of the release PR, D-2026-11-09-1)
- PR #46: Release 0.3.0: version bump, CHANGELOG, .zenodo.json (D-2026-11-09-1) (2026-11-09)
- PR #45: Platoon formation fixes and ring m-bar count (D-2026-11-08-5 to -7) (2026-11-09)
- PR #44: Ring roads with exits, off by default (D-2026-11-08-1 to -4) (2026-11-08)
- PR #43: Golden: paper_odca_platoon scenarios.py with the demand-scale option (2026-11-07)
- PR #42: Add train platooning, off by default, and the paper-odca-platoon golden (D-2026-11-05-1 to -6) (2026-11-05)

### What changed since 0.2.0
As a user of the package sees it. Every new capability is off by default, and the
paper-odca-des and paper-lc-logistic goldens recorded under 0.2.0 still pass unchanged (full-output
digests identical over their 28 runs, `tests/output_digest.py`).
- Train platooning: `odca.platoon` (`PlatoonConfig` on `ControllerConfig.platoon`, None by
  default), with whole-train lane changes behind `train_lane_changes`, off by default, that move
  no member away from its exit lane (D-2026-11-05-1, -3, -4, -6). m-bar and the AV share alpha are
  section counts per lane (D-2026-11-05-5). A third golden, `tests/golden/paper_odca_platoon/`,
  guards paper-odca-platoon (D-2026-11-05-2).
- Ring roads with exits and destination splits: `NetworkConfig.ring`, off by default, joins every
  lane end to end, measures distances to an exit around the ring and makes every destination an
  off-ramp, so a platoon member outside its exit lane splits off on a ring as on a freeway
  (D-2026-11-08-1, -3, -4). A missed ring exit is retried for at most `missed_exit_laps` more laps,
  default 1, then the next exit ahead is taken (D-2026-11-08-2).
- Platoon formation fixes: a member split off for its exit is not grouped again before its exit
  lane (D-2026-11-08-5); a solo vehicle joins a platoon next to it, counted as `total_joins`
  (D-2026-11-08-6). The m-bar section count counts every passage after the warm-up, once per lap
  on a ring (D-2026-11-08-7).

## 0.2.0 (tag `v0.2.0` on the merge of the release PR, D-2026-11-03-1)
- PR #41: Release 0.2.0: version bump, CHANGELOG, .zenodo.json (D-2026-11-03-1) (2026-11-03)
- PR #40: Accept two assumptions of 2026-10-03 (D-2026-10-04-1) (2026-10-04)
- PR #39: Let a vehicle hold as many cells as its length (D-2026-10-03-8) (2026-10-03, closes T1)
- PR #38: Docs: tag and DOI state, backlog trimmed, design of multi-cell vehicles (D-2026-10-03-7, -8) (2026-10-03)
- PR #37: Record idea I3: front seizes, rear releases with delay (2026-10-03)
- PR #36: Record idea I2: controller and single-driver responsibilities (2026-10-03)
- PR #35: Record idea I1: vehicles that hold several cells (2026-10-03)
- PR #34: Add two destination rules, off by default (D-2026-10-03-5, D-2026-10-03-6) (2026-10-03)
- PR #33: Sync the golden copy of paper-lc-logistic scenarios.py (2026-10-03)
- PR #32: Make the lane-change rate rule selectable (D-2026-10-03-4) (2026-10-03)
- PR #31: Pick the human driver class from the lane-change config; add MOBIL and Gipps runs to the paper-lc-logistic golden (D-2026-10-03-3) (2026-10-03)
- PR #30: Log lane changes with their reason; add the paper-lc-logistic golden (D-2026-10-03-1, D-2026-10-03-2) (2026-10-03)
- PR #29: Spell the author's name Demirtaş (2026-10-03)

### What changed since 0.1.0
As a user of the package sees it. Every new capability is off by default, and the
paper-odca-des golden recorded under 0.1.0 still passes unchanged.
- Lane changes are logged: every vehicle keeps a `LaneChangeRecord` per change (time, cell, from
  lane, to lane, reason), and a lateral request without a `LaneChangeReason` is an error
  (D-2026-10-03-1, D-2026-10-04-1).
- The human driver class follows the run's lane-change config (`HumanDriver.class_for`), which
  lets a paper run MOBIL and Gipps beside the logistic model (D-2026-10-03-3, D-2026-10-04-1).
- The logistic lane-change rate rule is selectable: `rate_rule` is `distance` (default, the 0.1.0
  rule), `second` or `evaluation` (D-2026-10-03-4).
- Two destination rules, both off by default: `dlc_keeps_destination` on the logistic config and
  `stops_for_offramp` on the driver config (D-2026-10-03-5, D-2026-10-03-6).
- A vehicle can hold several cells: `VehicleConfig.length`, default 1 (D-2026-10-03-8 to -10).
- A second golden, `tests/golden/paper_lc_logistic/`, guards paper-lc-logistic (D-2026-10-03-2).
- The author's name is spelled Demirtaş in `pyproject.toml` and `LICENSE`.

## 0.1.0 (tag `v0.1.0` at `23bbe99`, 2026-10-03)
- PR #28: Release a cell after tau, hold the follower's arrival instead (D-2026-10-02-6) (2026-10-03)
- PR #27: Count vehicle ids per run in VehicleFactory; fix two stale lines of text (2026-10-02)
- PR #26: One YAML conversion in params; edie_fd_points takes a SpaceTimeRegion (D-2026-10-02-5) (2026-10-02)
- PR #25: Never release a cell while its vehicle is in it; strict JSON reader; look_behind (D-2026-10-02-2 to -4) (2026-10-02)
- PR #24: Retrofit the architecture contract to the code (D-2026-10-02-1 to -3) (2026-10-02)
- PR #23: Re-record the paper-odca-des golden under the fixed lane-change rule (D-2026-09-22-3) (2026-09-22)
- PR #22: Re-record the paper-odca-des golden with never_entered counted over every vehicle (D-2026-09-22-2) (2026-09-22)
- PR #21: Add dlc_requires_advantage: DLC only toward a faster lane, off by default (D-2026-09-22-1) (2026-09-22)
- PR #20: Write cross-repo decision ids with the colon (2026-09-20)
- PR #19: Record that the model stays first order (D-2026-09-20-20) (2026-09-20)
- PR #18: Let the NaSch baseline post a speed limit on a cell (D-2026-09-20-19) (2026-09-20)
- PR #17: Close the last six assumptions (D-2026-09-20-13 to -18) (2026-09-20)
- PR #16: Count lane-change failures apart, close seven assumptions (D-2026-09-20-6 to -12) (2026-09-20)
- PR #15: Refresh the resume block: assumptions walked, occupancy reported (2026-09-20)
- PR #14: Report what a vehicle takes from the road beside what the road does to it (D-2026-09-20-5) (2026-09-20)
- PR #13: Make a speed limit take effect on the cell that posts it (D-2026-09-20-4) (2026-09-20)
- PR #12: Put the PR #11 line under Unreleased (2026-09-20)
- PR #11: Measure delay against the free-flow speed of each cell (D-2026-09-20-3) (2026-09-20)
- PR #10: Close the t=0 destination and travel-time-start assumptions as D-2026-09-20-1 and -2 (2026-09-20)
- PR #9: Neutral speed-ups from the code review (N8) (2026-09-19, closes N8)
- PR #8: Move the viewers into odca.viewer (N7) (2026-09-19, closes N7)
- PR #7: Add the experiment kit and the one 95% interval (N6) (2026-09-19, closes N6)
- PR #6: Return a SimulationResult from Simulation.run (N5) (2026-09-19, closes N5)
- PR #5: One lane-change request makes one lane change (N4b) (2026-09-19)
- PR #4: Split the driver from the vehicle (N4) (2026-09-19, closes N4)
- PR #3: One trait sampler for human drivers (N3) (2026-09-19, closes N3)
- PR #2: Configs with ConfigMixin and YAML, named origins and destinations, endpoint cells, incidents (2026-09-19, closes N2)
- PR #1: Package odca-des, fix simulator bugs, add lane-change rate rule, settle refactor design (2026-09-19)
- 2026-09-19: project initialised (`/init-project`, type `generic`).
