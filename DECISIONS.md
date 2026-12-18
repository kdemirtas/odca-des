# DECISIONS: odca-des
> One entry per decision, newest first, never edited after the fact: a reversed decision gets a
> new entry that names the one it replaces. Ids are `D-YYYY-MM-DD-n`. Code that implements a
> decision cites the id; `/reviewer` checks the citation both ways. `Source` says where the
> decision came from: Kerem directly, an `ASSUMPTIONS.md` row he accepted or corrected (the row
> then leaves that file, `/next-assumption`), or another project's decision this one inherits.

| Id | Decided | What | Source | Replaces |
|---|---|---|---|---|
| D-2026-12-18-4 | 2026-12-18 | Golden recordings are per platform: each paper's folder holds `fingerprint-<system>-<machine>.json` per platform (`linux-x86_64` the laptop, `darwin-arm64` the Mac), each naming its platform and, as information, its Python and numpy versions; the golden test compares against the recording of the platform it runs on and skips with a notice naming the recorded platforms where there is none. The laptop recordings stay as they are; the Mac does not reproduce them, and that is a recorded fact. All three goldens get a Mac recording beside the laptop's, and every paper number of paper-lc-logistic's revision is restated from Mac runs on 0.4.0 | Kerem, 2026-12-18, relayed by Claudine ("Run on the Mac, platform-tagged goldens"); closes A-2026-12-18-3 | D-2026-09-19-8 in part (one fingerprint per paper) |
| D-2026-12-18-3 | 2026-12-18 | Release 0.4.0 from `main` after this change merges, so paper-lc-logistic reruns every experiment of its Transportmetrica B revision on one tagged version (its plan D9): `pyproject.toml`, `uv.lock` and `.zenodo.json` say 0.4.0, CHANGELOG has the 0.4.0 section and notes the re-recorded paper-lc-logistic golden. Release step as for 0.3.0: tag `v0.4.0` on the merge commit, publish the GitHub release `odca-des 0.4.0`, Zenodo adds the version under concept 23117203. paper-odca-des (0.2.0) and paper-odca-platoon (0.3.0) do not move and keep their citations | Kerem, 2026-12-18, relayed by Claudine (paper-lc-logistic plan D9: run all experiments on one new odca-des release) | none; a new release under D-2026-10-03-7 |
| D-2026-12-18-2 | 2026-12-18 | The destination weight may have its own logistic curve: `dlc_keeps_destination_k` and `dlc_keeps_destination_r0` on the logistic lane-change config, default None (the driver's own `mlc_k` and `mlc_r0`), each falling back on its own; a value that is set must be above 0. Off by default: every golden is unchanged with both None | Kerem, 2026-12-18, relayed by Claudine (paper-lc-logistic plan E2: sweep the mandatory midpoint while the weight's curve stays fixed) | none; extends D-2026-10-03-5 |
| D-2026-12-18-1 | 2026-12-18 | With `dlc_keeps_destination` on, the weight w = 1 - P_MLC(r, n + 1) multiplies the discretionary curve's per-second probability p before the rate rule converts it over the exposure x: q = 1 - (1 - w p)^x (`HumanDriver._dlc_request_probability`). The cumulative probability over a stretch of exposure is then the same however the stretch is split into evaluations, and w p is the probability at x = 1. Not taken: the hazard multiplier q = 1 - (1 - p)^(w x), additive too but 29.3% instead of 25.0% at p = w = 0.5, x = 1, which changes what the weight means. The paper-lc-logistic golden is re-recorded; `dlc_keeps_destination` is off in the other two papers, whose full outputs are unchanged | Kerem, 2026-12-18, relayed by Claudine ("take the recommended option", paper-lc-logistic plan D1, and "record your decisions and assumptions"); Reviewer 1 of Transportmetrica B TTRB-2026-0848 | D-2026-10-03-5 in part (the weight multiplied the converted probability) |
| D-2026-11-09-1 | 2026-11-09 | Release 0.3.0 from `main` at `5e89801` (PR #42 to #45: train platooning, ring roads with exits, the platoon formation fixes and the ring m-bar count), so paper-odca-platoon cites the version its results come from. No paper-odca-des or paper-lc-logistic number moves; those papers keep citing 0.2.0. Release step as for 0.2.0: `v0.3.0` tag and a published GitHub release after Kerem has seen this change; the Zenodo GitHub link adds 0.3.0 under concept 23117203, metadata from `.zenodo.json` | Kerem, 2026-11-09, relayed by Claudine ("Release odca-des 0.3.0 and cite it": "fine") | none; a new release under D-2026-10-03-7 |
| D-2026-11-08-7 | 2026-11-08 | The section count of m-bar (`count_av_units`) counts every passage of the section cell after the warm-up: once per vehicle on an open road, once per lap on a ring; a platoon passing is one unit, and a new unit starts when one of its members passes again. A lane change into a cell of the same index is the same passage | Kerem, 2026-11-08, relayed by Claudine (fix the all-AV ring count); paper-odca-platoon finding of 2026-11-08 | D-2026-11-05-5 in part (each vehicle counted at its first arrival ever, then dropped if that was before the warm-up) |
| D-2026-11-08-6 | 2026-11-08 | A solo vehicle joins a platoon next to it: just behind the tail it becomes the new tail, just ahead of the leader the new leader, within `formation_gap` cells with no vehicle between, within `max_platoon_size`, and under the formation checks (speed difference, compatibility, shared path, against the joining vehicle when it leads). A new phase between formation and merges; counted as `PlatoonStatistics.total_joins`, not as a formation or a merge. No switch: the paper_odca_platoon golden is re-recorded with D-2026-11-08-5 | Kerem, 2026-11-08, relayed by Claudine ("proactive, look into them and fix"); paper-odca-platoon finding of 2026-11-08 (blocks from rest form pairs only) | D-2026-11-05-1 in part (a solo vehicle could join only another solo vehicle) |
| D-2026-11-08-5 | 2026-11-08 | Formation (and joins, D-2026-11-08-6) leave out a vehicle the split phase would take out: one within `split_lookahead` cells of its destination and outside its destination lane. A member that splits off for its exit stays solo until it reaches its exit lane. No switch: the old behaviour is a bug, and the paper_odca_platoon golden is re-recorded | Kerem, 2026-11-08, relayed by Claudine ("proactive, look into them and fix"); paper-odca-platoon finding of 2026-11-08 (about 11 formations per platoon with train lane changes off) | D-2026-11-05-1 in part (formation grouped any solo vehicle) |
| D-2026-11-08-4 | 2026-11-08 | On a ring, dcp compares two destinations by the shorter way round, and the shared path is taken from the rear vehicle (the formation candidate) forward to the exit it reaches first | accepted A-2026-11-08-3: Kerem, 2026-11-08, relayed by Claudine ("fine") | none |
| D-2026-11-08-3 | 2026-11-08 | `Lane.make_periodic` alone keeps its meaning (links only, open-road distances and exits); ring distances and exits come only with `NetworkConfig.ring` | accepted A-2026-11-08-2: Kerem, 2026-11-08, relayed by Claudine ("fine") | none |
| D-2026-11-08-2 | 2026-11-08 | `NetworkConfig.missed_exit_laps` (ring only, default 1): a vehicle that misses its exit on a ring drives at most that many more laps to it; when it misses it once more it takes the nearest other exit ahead, as a freeway vehicle takes the next ramp. 0 takes the next exit at the first miss. A negative value is refused | corrected A-2026-11-08-1: Kerem, 2026-11-08, relayed by Claudine ("add max number of laps before taking the next exit defaulting to 1") | D-2026-11-08-1 in part (a missed ring exit was retried without limit) |
| D-2026-11-08-1 | 2026-11-08 | Ring roads with exits, off by default: `NetworkConfig.ring` (False by default) joins every lane end to end when the road is built, measures distances to an exit forward around the ring (`Lane.cells_ahead`, `Lane.spacing`, `Vehicle.cells_to_destination`), makes every destination an off-ramp, and turns a missed exit into one more lap to the same exit (counted in `missed_exits`). The platoon controller uses the same distances, so a member outside its exit lane splits off on a two-lane ring as on a freeway. `Lane.make_periodic` alone keeps its old meaning (links only, open-road distances). Not part of 0.2.0 | Kerem, 2026-11-08, relayed by Claudine ("We can expand odca. We shouldn't change the original main logic."); paper-odca-platoon D-2026-11-08-6 | none |
| D-2026-11-05-6 | 2026-11-05 | With `train_lane_changes` on, a platoon changes lanes as a unit only when the change moves no member away from its exit lane: the target lane must lie on the side of every member's exit lane (a member already in its exit lane forbids any change). Otherwise the leader's request is refused, counted as `train_lc_refused_exit_side`, apart from refusals for want of room (`train_lc_refused_room`). Option B of paper-odca-platoon critic item M3-2 | Kerem, 2026-11-05 ("B, but leave the run for sometime else"), relayed by the paper's coordinator session | D-2026-11-05-4 in part (the leader's own mandatory change no longer steers the train) |
| D-2026-11-05-5 | 2026-11-05 | m-bar, the mean AV unit size, is a section count per lane: AVs crossing a cell in a lane after the warm-up over AV units crossing it (a platoon one unit, a solo AV a unit of 1), with the AV share alpha from the same crossings, from each `PlatoonDriver`'s membership log (`odca.platoon.measures`). It is the m-bar a paper reports; the on-road time average stays as the diagnostic `avg_av_unit_size_on_road` | paper-odca-platoon critic reports 02 (C2-2) and 03 (P-1, P-4), relayed by its coordinator session | none |
| D-2026-11-05-4 | 2026-11-05 | `PlatoonConfig.train_lane_changes` (off by default): a leader's lane change moves the whole train when the target lane is free over the train's length, else it is refused; off, no platoon member changes lanes. Attempts and grants are logged per platoon size. Kept while the platoon papers use it | paper-odca-platoon critic reports 01 (CR-3c, CR-6d) and 02 (R-3), relayed by its coordinator session | none |
| D-2026-11-05-3 | 2026-11-05 | The platoon is the train of paper-odca-platoon Section 4, fixing the frozen copy: the leader is the front member; members join only with no other vehicle between them and close up to adjacent cells; every member but the tail releases a cell at once; a member leaves at its own destination (no tolerance window), counted as a destination split, an end-of-trip dissolution or a size-one dissolution; platoon sizes are time-averaged after the warm-up | paper-odca-platoon critic report 01 (CR-6 a to c, CR-2d, M-8) and 02 (R-4), relayed by its coordinator session; paper-odca-platoon D-2026-09-19-5 | the frozen `code/odca/platoon/` of paper-odca-platoon |
| D-2026-11-05-2 | 2026-11-05 | paper-odca-platoon has a golden: `tests/golden/paper_odca_platoon/`, S3_dcp_70av seed 42 in quick mode (600 s, 60 s warm-up), fingerprinting the summary statistics, m-bar, the platoon statistics and the 9 counters | paper-odca-platoon switch-over (its HANDOVER N3) | none |
| D-2026-11-05-1 | 2026-11-05 | Train platooning is a capability of the package, off by default: `odca.platoon` (`Platoon`, `PlatoonDriver`, `PlatoonController`, `PlatoonStatistics`), configured by `ControllerConfig.platoon` (a `PlatoonConfig`, None by default); an unknown strategy raises. Hooks in the core: `Driver.release_tau` (the vehicle's release wait, tau unless overridden), `AutonomousController.driver_for` (the factory builds autonomous drivers through the controller), `Simulation.seed_platoons`, `SimulationResult.platoons`. `odca.simulation` may import `odca.platoon` | paper-odca-platoon switch-over (Papers rule: a capability a paper needs is added here, off by default; paper-odca-platoon D-2026-09-19-4) | none |
| D-2026-11-03-1 | 2026-11-03 | Release 0.2.0 from `main` as it stands (35 commits past `v0.1.0`), so paper-lc-logistic and paper-odca-des cite the version their results come from. No golden moves: every change since 0.1.0 is off by default or a log. The release step is a `v0.2.0` tag and a published GitHub release, made only after Kerem has seen this change; the Zenodo GitHub link then adds the 0.2.0 version under concept 23117203, with its metadata from `.zenodo.json` | Kerem, 2026-11-03 (relayed by Claudine: "Prepare odca-des release 0.2.0", and the Zenodo record as he read it) | none; a new release under D-2026-10-03-7 |
| D-2026-10-04-1 | 2026-10-04 | Two calls made without Kerem on 2026-10-03 stand as made: the lane-change log is always written and a lateral request needs a reason; the human driver class of a run follows the type of its lane-change config | accepted A-2026-10-03-1 and A-2026-10-03-2 (Kerem, in the paper-lc-logistic session: "all assumptions ok") | nothing |
| D-2026-10-03-10 | 2026-10-03 | A vehicle longer than one cell is refused with `stops_for_offramp` on: building it raises an error. Held at the stop line with its body in two lanes, it could neither drive on nor change lanes. Lifting the refusal is BACKLOG B17 | Kerem, 2026-10-03 (chose "Refuse the combination for now" at the review of N1) | none |
| D-2026-10-03-9 | 2026-10-03 | A vehicle whose body is still in two lanes does not start another lane change. At the exit the front is counted as exited when it reaches the destination, and the body cells are then left one crossing time apart (at the vehicle's speed, no slower than `escape_speed`), each cell's lock opening tau later | accepted A-2026-10-03-6 (Kerem, 2026-10-03: "assumption accepted") | none |
| D-2026-10-03-8 | 2026-10-03 | A vehicle has a length in cells (`VehicleConfig.length`, default 1) and holds every cell from its front to its rear. The front takes the next cell as today and the rear cell is given up behind it, so the body follows the path the front took, through a lane change too: a long vehicle changing lanes needs one free target cell and holds cells in both lanes until its rear has crossed. The length sits on the two existing vehicle configs; a mixed fleet is BACKLOG B16. Off by default: at length 1 every golden is unchanged | Kerem, 2026-10-03 (ideas I1 and I3; chose "Body follows the front" and "Length on the two configs only") | none |
| D-2026-10-03-7 | 2026-10-03 | One `main`. A core change is built on `main` behind a default that leaves every paper's golden unchanged; there is no second long-lived line. A paper that must not move installs a tag (`v0.1.0`), and a change that cannot keep the goldens is a new release under its own decision | Kerem, 2026-10-03 ("Agreed, 1 main") | none |
| D-2026-10-03-6 | 2026-10-03 | `stops_for_offramp` on a driver config (off by default): a vehicle outside its exit lane brakes for a stop line beside its off-ramp, one cell further back per extra lane to cross, waits there for a gap, and its mandatory change is certain while it is held at the line. A vehicle whose way to the exit lane is closed is not held. The end of the segment is not a stop line | Kerem, in the paper-lc-logistic session ("Fix both") | nothing |
| D-2026-10-03-5 | 2026-10-03 | `dlc_keeps_destination` on the logistic lane-change config (off by default): a discretionary change into a lane further from the destination lane is drawn with its probability times 1 - P_MLC(r, n + 1) | Kerem, in the paper-lc-logistic session ("Fix both") | nothing |
| D-2026-10-03-4 | 2026-10-03 | The logistic lane-change config has a `rate_rule`: `distance` (the default and the model's rule: MLC per 5.2 cells driven, DLC per second), `second` (both per second) or `evaluation` (both per evaluation). The two others exist so a paper can measure what the rule changes; they are not removed | paper-lc-logistic:D-2026-10-03-5 (Kerem: the rate rule is a contribution with its own experiment) | none; extends D-2026-09-19-22 |
| D-2026-10-03-3 | 2026-10-03 | A `HumanDriver` subclass names the lane-change config class it decides with (`lane_change_config`), and `VehicleFactory` builds the subclass registered for the run's human `lane_change` config (`HumanDriver.class_for`): `HumanDriver` itself for the logistic model, an error for a model no class is registered for. The config alone still says which model a run uses | A-2026-10-03-2 (unattended, paper-lc-logistic `/orchestrate` run); paper-lc-logistic A-2026-10-03-2 | none |
| D-2026-10-03-2 | 2026-10-03 | paper-lc-logistic has a golden: `tests/golden/paper_lc_logistic/`, two runs at seed 42 (300 s, 30 s warm-up), human-driven only and 50% AVs, fingerprinting the 9 statistics, the 9 counters and the lane-change totals by kind | paper-lc-logistic:D-2026-10-03-3, its switch-over | none |
| D-2026-10-03-1 | 2026-10-03 | Every lane change that happens is logged on its vehicle as a `LaneChangeRecord` (time, cell, from lane, to lane, reason), and `Vehicle.request_direction` refuses LEFT or RIGHT without a `LaneChangeReason`. Always on, no switch: a log draws no random number and moves no golden | A-2026-10-03-1 (unattended, paper-lc-logistic `/orchestrate` run); BACKLOG B2 | none |
| D-2026-10-02-6 | 2026-10-02 | A cell's lock opens tau after its vehicle takes the next cell, whatever the crossing time, and a vehicle that holds the lock of a cell another vehicle is still in waits at the boundary until that one has left (`Vehicle._wait_until_left`, at arrival and at placement in the origin cell). Two vehicles are never in one cell, and two vehicles at the same speed keep tau + d / v at every speed. The golden is re-recorded, 350 of 508 values move | Kerem, 2026-10-02 (paper-odca-des: "Option 2, with the full run at night time not now"; its D-2026-10-02-4) | D-2026-10-02-4 |
| D-2026-10-02-5 | 2026-10-02 | `edie_fd_points(vehicles, region, interval)` takes one `SpaceTimeRegion` (first cell, end cell, start time, end time, lanes) in place of five separate values; the function had 7 parameters against a limit of 6. Same arithmetic, same output | Kerem, 2026-10-02 (chose "One SpaceTimeRegion") | none |
| D-2026-10-02-4 | 2026-10-02 | A cell's lock opens tau after its vehicle takes the next cell, and never while the vehicle is still in the cell: a vehicle that needs longer than tau to cross keeps the lock until it has left. Two vehicles are never in one cell. The golden is re-recorded, 348 of 504 values move | Kerem, 2026-10-02 ("agree with your narrower idea") | none |
| D-2026-10-02-3 | 2026-10-02 | The per-seed JSON reader is strict: `label`, `av_penetration`, `seed`, `hdv_action_interval`, `av_action_interval`, `stats` and `counters` are all required, and a file missing one is refused with its path and the key, where today a missing `hdv_action_interval` is read as 1.0 | Kerem, 2026-10-02 (`/architect` retrofit) | none |
| D-2026-10-02-2 | 2026-10-02 | The rear gap scan of `Driver.accepts_gap` reads `look_behind`; `look_ahead` is the forward range only. The field stays in `DriverConfig` and both driver YAMLs | Kerem, 2026-10-02 (`/architect` retrofit) | none |
| D-2026-10-02-1 | 2026-10-02 | `dlc_requires_advantage` is removed when the last ODCA paper has switched onto this package: the faster-lane rule becomes the only rule and the flag is deleted, unless a paper has recorded a need for the old rule by then | Kerem, 2026-10-02 (`/architect` retrofit) | none; gives D-2026-09-22-1 its removal date |
| D-2026-09-22-3 | 2026-09-22 | The paper-odca-des golden runs with `dlc_requires_advantage: true`, the paper's own rule, and is re-recorded: 24 runs, 352 of 508 fingerprint values move (every trip statistic and every lane-change counter), 156 stay (seeds, configs, controller updates, patience failures) | paper-odca-des HANDOVER NEXT 2 (its D-2026-09-22-5), the rerun finished 2026-09-22 | none |
| D-2026-09-22-2 | 2026-09-22 | The paper-odca-des golden passes `result.vehicles` to `summary_statistics`, not `completed_vehicles`, so `num_never_entered` counts over every vehicle as the function documents; re-recorded fingerprint, only that key moves (24 runs: 0 to between 6 and 28 per run), every other stat identical | the wiring half of paper-odca-des HANDOVER NEXT 2 (its D-2026-09-22-5), applying D-2026-09-20-5 | none |
| D-2026-09-22-1 | 2026-09-22 | `dlc_requires_advantage` on the lane-change config, `False` by default: when set, the discretionary curve is evaluated only toward a neighbouring lane that is faster than the current one, so a lane with no speed advantage is never a DLC candidate. This is option B of `docs/lane-change-rate.md` (S1 1.94 lane changes per vehicle-km against 2.27, 900 s seed 1). Off by default so no golden moves; paper-odca-des turns it on (its D-2026-09-22-5) and reruns | paper-odca-des, Kerem 2026-09-22 ("isn't there a 3rd way? fix it?", then option 1) | none |
| D-2026-09-20-20 | 2026-09-20 | The model stays first order: no vehicle acceleration or deceleration bound. The spacing rule sets speed from spacing, and bounding one side without the other does not describe a vehicle. Built, measured and removed the same day | Kerem, 2026-09-20 ("adding acceleration without deceleration is not sound, let's remove it as well") | none |
| D-2026-09-20-19 | 2026-09-20 | The NaSch baseline can carry a per-cell posted limit (`NaSchConfig.cell_v_max`, `None` by default): R1 accelerates only to what the cells the vehicle would cross this step allow, which is the rule ODCA's `Cell.speed_limit` already follows | Kerem, 2026-09-20 (the paradigm figure needs both models in one speed-limit zone) | none |
| D-2026-09-20-18 | 2026-09-20 | A cell's eight neighbour links are set when the road is built; code that reshapes a road afterwards relinks it (`Lane.make_periodic`, `Freeway.link_neighbours`) and no script writes `cell._next` | Kerem, accepted A-2026-09-19-19 | none |
| D-2026-09-20-17 | 2026-09-20 | A target cell that is occupied or locked is a failed lane-change attempt, counted with the gap failures in `gap_rejections`; it is not a separate kind | Kerem, accepted A-2026-09-19-5 | none |
| D-2026-09-20-16 | 2026-09-20 | The viewers take a `SimulationResult` (`TrafficVisualizer.from_result`, `animate_result`, `plot_trajectories`) instead of 7 to 11 arguments, and the time-space diagram joins consecutive records by lane rather than splitting on a 2 s time gap | Kerem, accepted A-2026-09-19-17 | none |
| D-2026-09-20-15 | 2026-09-20 | The experiment kit is `odca.experiment` (`RunRecord`, `run_once`, strict per-seed JSON that refuses a duplicate seed, aggregation into today's CSV schema) and `odca.analysis.mean_ci95` is the package's one 95% interval, Student t to 30 degrees of freedom and 1.96 above | Kerem, accepted A-2026-09-19-16 | none |
| D-2026-09-20-14 | 2026-09-20 | `Simulation.run()` returns a frozen `SimulationResult` (`config`, `vehicles`, `num_generated`, `counters`) with the completed and still-active counts derived and `config_yaml()` to rerun it; the result dict is gone and per-seed JSON keeps its keys | Kerem, accepted A-2026-09-19-15 | none |
| D-2026-09-20-13 | 2026-09-20 | `AutonomousController` with drivers registering at build time, vehicle kinds told apart by `vehicle.kind` (`"human"`, `"autonomous"`) instead of `vtype`, and one `VehicleFactory` for the generators and the t=0 vehicles; the config fields keep `av_`/`hdv_` | Kerem, accepted A-2026-09-19-14 | none |
| D-2026-09-20-12 | 2026-09-20 | The vehicle-to-driver link is the calls the vehicle already made (`evaluate_speed`, `evaluate_direction`, `sees_blockage`, `accepts_gap`, `merge_priority`, plus tau, action interval and patience), the vehicle counts moves and the driver counts decisions, and `lc_failures` becomes two stored counters, `lc_patience_failures` and `gap_rejections` | Kerem, accepted A-2026-09-19-13 with the counter split he asked for | none |
| D-2026-09-20-11 | 2026-09-20 | The eight old `Vehicle` class constants are config fields with their old values as defaults: the movement ones in `VehicleConfig`, the decision ones in `DriverConfig`, not one run-wide value in `SimConfig` | Kerem, accepted A-2026-09-19-12 | none |
| D-2026-09-20-10 | 2026-09-20 | Exposure starts at the first direction evaluation, which therefore carries none and can only fire a forced change, and it resets at every evaluation, including those inside the discretionary cooldown, which stays refractory rather than banking time | Kerem, accepted A-2026-09-19-7 | none |
| D-2026-09-20-9 | 2026-09-20 | The lane-change exposure references are one free-flow driver-second: `MLC_REFERENCE_CELLS` 5.2 cells (one second at v_max) for the mandatory curve, one second for the discretionary one, which is what the published curve parameters mean | Kerem, accepted A-2026-09-19-6 | none |
| D-2026-09-20-8 | 2026-09-20 | A vehicle that reaches the last cell outside its end lane leaves the network there and counts as a missed exit, the same counter a missed off-ramp increments; it is never held on the road or rerouted | Kerem, accepted A-2026-09-19-11 | none |
| D-2026-09-20-7 | 2026-09-20 | The any-lane destination `end` stays beside the per-lane ends; the lane-drop bottleneck, the incident and the scalability benchmark send all their demand and their placed vehicles to it, S1-S4 use the per-lane ends | Kerem, accepted A-2026-09-19-10 | none |
| D-2026-09-20-6 | 2026-09-20 | Origins and destinations keep readable names (`mainline_lane_<n>`, `onramp_<k>`, `offramp_<k>`, `end_lane_<n>`, `end`); the dissertation's letters stay in the dissertation and in the manuscript prose | Kerem, accepted A-2026-09-19-9 | none |
| D-2026-09-20-5 | 2026-09-20 | Occupancy is reported beside density: every trajectory record carries T_acq as well as T_arr, and the run reports the mean cells a vehicle holds, the wait at its origin and how many never got on | Kerem, corrected A-2026-09-19-4; closes BACKLOG B10 | none |
| D-2026-09-20-4 | 2026-09-20 | A speed limit takes effect on the cell that posts it: arriving in a cell whose limit differs, the driver picks the speed again before that cell is crossed; `react_now` and the driver interrupt are gone | Kerem, 2026-09-20 | none |
| D-2026-09-20-3 | 2026-09-20 | Free-flow speed is per vehicle and per cell, v_f(n, c) = min(v_max(n), v_lim(c)); delay is the per-cell excess over it, so a cell driven at a posted limit adds no delay | Kerem, corrected A-2026-09-19-3 | none |
| D-2026-09-20-2 | 2026-09-20 | Travel time is measured from the moment a vehicle takes its origin cell; the wait before that stays out of every reported metric. Kerem prefers it reported separately, which waits for the next run that regenerates the result files (BACKLOG B10) | Kerem, accepted A-2026-09-19-2 | none |
| D-2026-09-20-1 | 2026-09-20 | Vehicles placed on the road at t=0 follow the same destination rule as generated traffic: bound for the segment end, leaving from any lane | Kerem, accepted A-2026-09-19-1 | none |
| D-2026-09-19-35 | 2026-09-19 | Neutral speed-ups from the code review: cell neighbour links set once when the road is built, a per-lane count of closed cells, exited AVs dropped from the controller, dead code removed | ASSUMPTIONS A-2026-09-19-19, made unattended (orchestrate loop) | none |
| D-2026-09-19-34 | 2026-09-19 | Viewers live in `odca.viewer` and take a run result; the paper keeps two thin command-line scripts | ASSUMPTIONS A-2026-09-19-17, made unattended (orchestrate loop); implements paper-odca-des D-2026-09-19-9 | none |
| D-2026-09-19-33 | 2026-09-19 | Experiment kit `odca.experiment` (run records, strict per-seed JSON, aggregation) and the one interval `odca.analysis.mean_ci95`; papers keep only what they measure | ASSUMPTIONS A-2026-09-19-16, made unattended (orchestrate loop); implements paper-odca-des D-2026-09-19-9 | none |
| D-2026-09-19-32 | 2026-09-19 | `Simulation.run()` returns a `SimulationResult` (config, vehicles, generated count, `RunCounters`) instead of a dict | ASSUMPTIONS A-2026-09-19-15, made unattended (orchestrate loop) | none |
| D-2026-09-19-31 | 2026-09-19 | A lane-change request is used up by the lane change it makes: one decision, one lane change | Kerem (fix every bug; manuscript tex:335 "initiating a mandatory lane change") | none |
| D-2026-09-19-30 | 2026-09-19 | Driver split as built: `Vehicle(env, cfg, driver, origin_cell, destination)`, `HumanDriver`, `AutonomousDriver` registering with `AutonomousController`, one `VehicleFactory`; the seven `Vehicle` constants become `VehicleConfig`/`DriverConfig` fields with the same defaults; the link contract widened to the calls the vehicle already made | ASSUMPTIONS A-2026-09-19-12 to -14, made unattended (orchestrate loop) | none |
| D-2026-09-19-29 | 2026-09-19 | Scenario data (network, demand) belongs to the papers; `SimConfig` requires it and keeps only generic defaults | ASSUMPTIONS A-2026-09-19-8, accepted by Kerem | none |
| D-2026-09-19-28 | 2026-09-19 | `Incident`: cells blocked or slowed for a set time, then restored; listed in `SimConfig.incidents` | Kerem | none |
| D-2026-09-19-27 | 2026-09-19 | `OriginCell` and `DestinationCell` subclass `Cell`; transparent unless given a speed limit, which meters inflow or throttles outflow | Kerem | none |
| D-2026-09-19-26 | 2026-09-19 | Demand is veh/h per named (origin, destination) pair, one generator per pair; the network declares its origins and destinations, including one end per lane; S1 spreads end traffic over the four lane ends | Kerem | D-2026-09-19-11 (any-lane segment end, for S1) |
| D-2026-09-19-25 | 2026-09-19 | YAML configs: package defaults (vehicle, driver, controller) in `odca/configs/`, scenarios in each paper's `code/configs/`; `odca://`, file references and `_base_` overrides; `model` picks a lane-change family member | Kerem | none |
| D-2026-09-19-24 | 2026-09-19 | Driver split from Vehicle: `HumanDriver` (own process) and `AutonomousDriver` (called by `AutonomousController`); two-way link with a narrow contract; `HDV`/`AV` subclasses and the `vtype`/`dlc_enabled`-by-type switches go | Kerem | none |
| D-2026-09-19-23 | 2026-09-19 | One config per class: dataclass schemas plus `ConfigMixin`, all in `odca/params.py`; omegaconf validates once per run, frozen dataclasses inside; runtime objects (env, streams, cells) passed beside the config | Kerem | none |
| D-2026-09-19-22 | 2026-09-19 | MLC probability is per 5.2 cells driven, DLC probability per second (cooldown stays a refractory period); each evaluation converts over its exposure, q = 1-(1-p)^x | Kerem | none |
| D-2026-09-19-20 | 2026-09-19 | Measurement fixes: SimPy event count, all speed evaluations counted, lane changes per km over distance driven, space-mean speed in passage-time density | Kerem (fix every bug) | none |
| D-2026-09-19-19 | 2026-09-19 | AVs act at the controller rate, a blocked AV retries every controller_dt; vehicles placed at t=0 follow the AV share | Kerem (fix every bug) | none |
| D-2026-09-19-18 | 2026-09-19 | A lane change counts and starts its cooldown when it happens; the cooldown applies to discretionary changes only | Kerem (fix every bug) | none |
| D-2026-09-19-17 | 2026-09-19 | One exit path; a missed off-ramp retargets the next off-ramp or the segment end and is counted; a lateral request granted at patience expiry is released | Kerem (fix every bug) | none |
| D-2026-09-19-15 | 2026-09-19 | Delay is the per-cell sum of max(0, T_arr(c+1) - T_arr(c) - l/v_f) | Kerem (paper is the spec, paper-odca-des D-2026-09-19-16) | none |
| D-2026-09-19-14 | 2026-09-19 | Summary metrics cover every vehicle exiting in [warm-up, end], whenever it entered | Kerem (paper is the spec) | none |
| D-2026-09-19-13 | 2026-09-19 | The lane-change safety check rejects a target cell that has an occupant or a lock holder | Kerem (bugs first) | none |
| D-2026-09-19-12 | 2026-09-19 | Position changes only in `Vehicle._on_cell_change`, at arrival; the lock follows delayed release separately | Kerem (his `on_cell_change` design) | none |
| D-2026-09-19-11 | 2026-09-19 | Segment-end vehicles exit from their current lane | Kerem (paper is the spec) | none |
| D-2026-09-19-10 | 2026-09-19 | MIT license | inherited: paper-odca-des D-2026-09-19-10 | none |
| D-2026-09-19-9 | 2026-09-19 | Package scope: core, parameter types, analysis with the one CI function, NaSch, viewers (extra), experiment kit | inherited: paper-odca-des D-2026-09-19-9 | none |
| D-2026-09-19-8 | 2026-09-19 | Papers use this package as an editable path dependency; each paper's golden fingerprint is a test here | inherited: paper-odca-des D-2026-09-19-8 | none |
| D-2026-09-19-2 | 2026-09-19 | Parameter types live in `odca/params.py`; nothing in `odca` imports a paper's `config` | inherited: paper-odca-des D-2026-09-19-2 | none |
| D-2026-09-19-1 | 2026-09-19 | Package created from paper-odca-des `code/odca/`, history kept, under this doc set | Kerem (paper-odca-des D-2026-09-19-6 to -10) | none |
| D-2026-03-14-1 | 2026-03-14 | Randomness comes from one `SeedSequence` stream per source, shared by all vehicles, not one per vehicle | inherited: paper-odca-des D-2026-03-14-1 | none |

## D-2026-12-18-4: golden recordings are per platform

**What.** `tests/golden/<paper>/fingerprint-<system>-<machine>.json`, one file per platform the golden was recorded on, the tag being `platform.system()` in lower case and `platform.machine()`: `linux-x86_64` for Kerem's Ubuntu laptop (HP; `grub-efi-amd64` in the machine inventory), `darwin-arm64` for his Mac. Each file carries `"platform": {"tag", "python", "numpy"}`; the tag must match the file name, the versions are information. `tests/test_golden.py` reads the recording of the platform it runs on; a paper with no recording for it skips every run with a notice that names the platforms that have one, so a skipped golden is visible, not a pass. `--write-golden` writes this platform's file only (without xdist). The laptop recordings are the files as they were on `main` at `93be6b4`, renamed and given the block with `null` versions; the Mac recordings are made on this change for all three papers, paper_odca_des and paper_odca_platoon on numbers the unchanged `main` also produces on the Mac (their full outputs did not move with D-2026-12-18-1). Every paper number of paper-lc-logistic's Transportmetrica B revision is restated from Mac runs on 0.4.0. `docs/golden-platforms.md` holds the rule and how to add a platform.

**Evidence.** Kerem, 2026-12-18, relayed by Claudine, choosing among running on the Mac with platform-tagged goldens, running on the laptop, or running on the Mac and re-recording there only: "Run on the Mac, platform-tagged goldens". The finding of the same day (A-2026-12-18-3, closed by this entry): in a fresh venv on the Mac, 22 of the 30 recorded golden runs of the unchanged `main` fail, every human-heavy run, the 8 high-AV runs pass, under Python 3.10, 3.11, 3.12 and 3.13 from the lock; two runs in one environment agree exactly; numpy's streams are identical across the lock's numpy versions; GitHub `main` equals the local base. The difference is the platform's, not the package's.

**Replaces.** D-2026-09-19-8 in part: a paper's golden is still a test here, but as one recording per platform, not one file.

**Cited by.** `tests/test_golden.py`, `docs/golden-platforms.md`, `ARCHITECTURE.md` (contracts, proof strategy).

## D-2026-12-18-3: release 0.4.0

**What.** odca-des 0.4.0 is `main` after the merge of the branch that carries D-2026-12-18-1 and -2 plus the version bump: `pyproject.toml`, `uv.lock` and `.zenodo.json` say `0.4.0`, and `CHANGELOG.md` lists what changed since 0.3.0 (the destination weight before the rate conversion, the weight's own curve, the re-recorded paper-lc-logistic golden). paper-lc-logistic reruns every experiment of its Transportmetrica B revision on 0.4.0 and cites it (its plan D1 and D9). paper-odca-des keeps citing 0.2.0 and paper-odca-platoon 0.3.0: `dlc_keeps_destination` is off in both, so 0.4.0 reproduces their results as those versions do. The release step, after Kerem's OK and the merge, is the one of D-2026-11-03-1 and D-2026-11-09-1: tag `v0.4.0` on the merge commit, publish a GitHub release named `odca-des 0.4.0` from that tag; the Zenodo GitHub link adds the version under concept 23117203 with the metadata of `.zenodo.json`, whose description now names the revised lane-change manuscript as the one this version produced.

**Evidence.** Kerem, 2026-12-18, relayed by Claudine: take the paper plan's recommended option (D1: fix the order and rerun every experiment; D9: run them all on one new odca-des release). Full-output digests of the paper-odca-des and paper-odca-platoon runs are identical before and after the fix (`tests/output_digest.py`, this change, STATUS 2026-12-18).

**Replaces.** nothing; a new release under D-2026-10-03-7.

**Cited by.** `pyproject.toml` (`version`), `.zenodo.json`, `CHANGELOG.md` (0.4.0).

## D-2026-12-18-2: the destination weight may have its own curve

**What.** `LogisticLaneChangeConfig.dlc_keeps_destination_k` and `dlc_keeps_destination_r0`, both `Optional[float]`, default None. `HumanDriver._keeps_destination_weight` computes 1 - P_MLC(r, n + 1) with the steepness and the midpoint of these two fields, taking the driver's own `mlc_k` or `mlc_r0` for each one that is None. A value that is set and not above 0 is refused when the config is built, as a rate rule that does not exist is. With both None the weight is what D-2026-10-03-5 defined, so every golden is unchanged.

**Evidence.** paper-lc-logistic plan E2 (Kerem, 2026-12-18, relayed by Claudine): the revision sweeps the mandatory midpoint `mlc_r0`, and with the weight tied to the same curve every point of the sweep would also move the destination rule; a curve of the weight's own holds it fixed. `tests/test_destination_rules.py`: the weight equals the driver's own curve with both None, the given curve when set, and one of the two set leaves the other the driver's; 0, a negative value and a string are refused.

**Replaces.** nothing; extends D-2026-10-03-5.

**Cited by.** `odca/params.py` (`LogisticLaneChangeConfig`), `odca/entity/driver.py` (`_keeps_destination_weight`).

## D-2026-12-18-1: the destination weight goes before the rate conversion

**What.** `HumanDriver._dlc_request_probability(side, side_speed, exposure)` is the probability that one direction evaluation requests a discretionary change into `side`: the curve's per-second probability p = P_DLC(dv), times the destination weight w = 1 - P_MLC(r, n + 1) when `dlc_keeps_destination` is on, converted over the exposure x by the rate rule, q = 1 - (1 - w p)^x. `_dlc_direction` draws against it, after the same blockage and speed-advantage checks as before, so no random number is drawn or skipped differently. Until this change the weight multiplied the converted probability, q = w (1 - (1 - p)^x). The alternative of a hazard multiplier, q = 1 - (1 - p)^(w x), was not taken: it is additive over splits of the exposure too, but at p = w = 0.5 and x = 1 it gives 29.3%, not 25.0%, so "weight" would no longer be the share of the probability that is left.

**Evidence.** Reviewer 1 of paper-lc-logistic (Transportmetrica B, TTRB-2026-0848, major revision received 2026-12-18): with the weight applied after the conversion the weighted probability over one second of exposure depends on how often the driver evaluates, p = 0.5 and w = 0.5 giving 25.0% at one evaluation, 27.1% at two half-second evaluations, 28.9% at ten (10 Hz) and 29.3% in the limit; the paper session checked it against `odca/entity/driver.py` lines 519 to 522 and agreed. Kerem, 2026-12-18, relayed by Claudine: take the paper plan's recommended option D1 (fix the order, rerun every experiment). Weighed first, (1 - w p)^(x/k · k) = (1 - w p)^x: every split gives 25.0%, the algebra of D-2026-09-19-22. `tests/test_destination_rules.py`: the cumulative probability over one second is 0.25 at one, two and ten evaluations, computed from the rule. The paper-lc-logistic golden moved and is re-recorded; in the same environment, before to after the fix, the human-driven logistic run goes from 3,467 to 3,520 veh/h, mean delay 20.8 to 22.0 s, lane changes 2,141 to 1,985 (DLC 1,470 to 1,379, MLC 671 to 606), missed exits 9 to 6; the 50% AV run from 4,213 to 4,147 veh/h, 11.2 to 11.9 s, 1,947 to 1,723 (DLC 1,271 to 1,121, MLC 676 to 602), missed exits 16 to 9. The MOBIL and Gipps runs of that golden do not use the weight and are identical before and after. `dlc_keeps_destination` is off in paper-odca-des and paper-odca-platoon: their full-output digests are identical before and after (`tests/output_digest.py`, STATUS 2026-12-18), and neither golden is re-recorded.

**Replaces.** D-2026-10-03-5 in part: the weight stays, its place in the arithmetic moves before the conversion.

**Cited by.** `odca/entity/driver.py` (`_dlc_request_probability`), `odca/params.py` (`dlc_keeps_destination`), `docs/lane-change-rate.md`.

## D-2026-11-09-1: release 0.3.0

**What.** odca-des 0.3.0 is `main` as of `5e89801` (the merge of PR #45) plus the version bump: `pyproject.toml`, `uv.lock` and `.zenodo.json` say `0.3.0`, and `CHANGELOG.md` lists what changed since 0.2.0 (train platooning, ring roads with exits and destination splits with `missed_exit_laps` default 1, the platoon formation fixes, the ring m-bar count). paper-odca-platoon cites 0.3.0; its runs used `ef26dd4`, whose package code is what `5e89801` holds. paper-odca-des and paper-lc-logistic keep citing 0.2.0, which reproduces their results as 0.3.0 does. The release step, after Kerem's OK on this change, is the one of D-2026-11-03-1: merge, tag `v0.3.0` on the merge commit, publish a GitHub release named `odca-des 0.3.0` from that tag; the Zenodo GitHub link adds the version under concept 23117203. The `.zenodo.json` description now names the platooning manuscript as the one this version produced, and the two earlier manuscripts as reproduced unchanged.

**Evidence.** Kerem, 2026-11-09, relayed by Claudine: "Release odca-des 0.3.0 and cite it": "fine". Full-output digests of the paper-odca-des and paper-lc-logistic runs are identical across PR #44 and PR #45 (STATUS, 2026-11-08); the full suite passes on the bumped tree.

**Replaces.** nothing; a new release under D-2026-10-03-7.

**Cited by.** `pyproject.toml` (`version`), `.zenodo.json`, `CHANGELOG.md` (0.3.0).

## D-2026-11-08-7: the section count counts every lap on a ring

**What.** `odca.platoon.measures.count_av_units` takes every passage of the section cell (an arrival in a cell with that index whose previous trajectory record was in another index) at or after `start_time`, in the lane of that arrival. Solo AV passages are one unit each; the passages of one platoon's members are put in time order and split into passages of the train, a new one starting when a member already in the current one passes again (`_train_passages`). On an open road a vehicle passes a cell index once, so the count is the old one.

**Evidence.** Kerem, 2026-11-08, relayed by Claudine. paper-odca-platoon (rerunning on 42c5973, `code/run_ring_mixed.py`) read m-bar 1.00 on every all-AV ring with platoons (size cap 10 at every density: on-road average 7.69 at 0.6 veh/cell), and at caps 3 and 5 up to 0.3 veh/cell. Cause, a bug: the count took each vehicle's first arrival in the section cell ever, then dropped it if it came before the warm-up. On a ring every vehicle has passed every section long before a 500 s warm-up ends, so nothing was counted; the count was 0 AVs over 0 units, and the paper's script turns a 0 into 1.0. In mixed traffic some vehicles first reach a section after the warm-up, so a small, arbitrary subset was counted, which is why it agreed roughly. Reproduced on a 300-cell all-AV `make_periodic` ring (density 0.3, cap 10, 300 s, 100 s warm-up): before, 0 AVs and 0 units counted; after, 1,558 AV passages in 244 units, m-bar 6.39 against the on-road average 6.43. At AV share 0.5: 1.82 against 1.85 (before: 1.81 from 85 of the AVs only). Tests: `tests/test_platoon.py` (an all-AV ring: the count sees more than one lap per vehicle and matches the on-road average within 10%; a platoon passing twice is two units).

**Outputs that change.** No run output: the measure is computed from the trajectories after a run. The paper_odca_platoon golden (which fingerprints the section counts of S3_dcp_70av) is unchanged, and on all 13 paper_odca_platoon freeway scenarios (quick, seed 42) the old and new counts are equal at every 25th cell, per lane and over every lane. `tests/output_digest.py`: identical to the previous commit of this branch (43 of 43). What changes is m-bar on a ring: paper-odca-platoon's ring figures (`run_ring_mixed.py`, the pure-platoon ring FD) need it recomputed.

**Replaces.** D-2026-11-05-5 in part. **Cited by.** `odca/platoon/measures.py`, `tests/test_platoon.py`.

## D-2026-11-08-6: a solo vehicle joins a platoon next to it

**What.** A management phase between formation and merges (`PlatoonController._evaluate_joins`). In each lane the platoons and the groupable solo vehicles (D-2026-11-08-5) are ordered front first; a solo vehicle and a platoon next to each other (within `formation_gap` cells, no vehicle between) join when the platoon has room under `max_platoon_size` and they pass the formation checks: a solo vehicle behind the tail against the leader, a solo vehicle ahead of the leader against every member with itself as the leader. Behind, it becomes the tail (`Platoon.join_at_tail`); ahead, the leader (`Platoon.join_at_front`). Counted as `PlatoonStatistics.total_joins`. Two platoons still merge only in the merge phase, under its own rule; a platoon is never cut to fill another up to the cap, so a block of 7 under a cap of 5 can end as 3 and 4.

**Evidence.** Kerem, 2026-11-08, relayed by Claudine: "proactive, look into them and fix." paper-odca-platoon (f3b6c62, `review/self/physica_a_plan.md`) found that solo AVs placed in consecutive cells form pairs that never grow. Cause: from rest the vehicles of a queue start one after another, so at the first management cycle the third vehicle's speed differs from the leader's by more than `formation_speed_diff` (5.2 against 3.27 cells/s). The leader takes only the second vehicle, the fourth and fifth form a pair, and the third is left solo between two pairs. Formation grouped only solo vehicles and merges only platoons, so nothing could take it, and it blocked the two pairs from merging for good. A rule with an unwanted effect rather than a coding slip: no rule existed for a solo vehicle next to a platoon. Reproduced on paper-odca-platoon's two-lane ring (2,000 cells, blocks of 5 in lane 2, EMP): before, 24 pairs and 12 solo vehicles from t = 1 s to 15 s; after, 12 platoons of 5 from t = 2 s. Tests: `tests/test_platoon_formation.py` (blocks of 3, 5, 8 and 10 from rest become one platoon at caps 10, 5, 8, 10; a block of 7 under a cap of 5 becomes two platoons; a tail and a front join; a join keeps the cap and the strategy).

**Replaces.** D-2026-11-05-1 in part. Changes every platooning run; see D-2026-11-08-5 for the outputs. **Cited by.** `odca/platoon/controller.py`, `odca/platoon/platoon.py`, `tests/test_platoon_formation.py`, `tests/output_digest.py`.

## D-2026-11-08-5: a member split off for its exit is not grouped again

**What.** Formation and joins take only solo vehicles that the split phase would leave alone (`PlatoonController._groupable_solos`): not a vehicle within `split_lookahead` cells of its destination and outside its destination lane (`_must_leave`). Such a vehicle stays solo until it is in its exit lane, where it may platoon again.

**Evidence.** Kerem, 2026-11-08, relayed by Claudine: "proactive, look into them and fix." paper-odca-platoon (f3b6c62) measured about 11 formations per original platoon on its ring with exits with train lane changes off, for every strategy, EMP included with 0 destination splits. Cause, a bug: the split phase lets a member go 150 cells (`split_lookahead`) before its exit, and the formation phase of the same cycle groups the members again, because they are still adjacent, in one lane, compatible, and share more than `min_shared_path` (100) cells. Next cycle they split again. The loop ran every second from 150 to 100 cells before the exit, so the members never got a decision as solo vehicles in which to change lanes; they changed only after the shared path fell below 100. Reproduced on the ring (EMP, blocks of 5 in lane 2, exits on lane 1, train lane changes off, seed 42): 11.17 formations per original platoon before, 1.75 after. The remaining 0.75 are platoons formed again in the exit lane after the lane change, where nothing splits them. Tests: `tests/test_platoon_formation.py` (no formation outside the exit lane after the split, at most one in it; a platoon with nothing to split it is formed once).

**Outputs that change** (with D-2026-11-08-6; neither changes a run without platooning). `tests/output_digest.py` against main 22bfe81, 43 runs: the 28 runs of paper_odca_des and paper_lc_logistic are identical; 11 of the 15 paper_odca_platoon runs differ, every one with platoons: the golden S3_dcp_70av seed 42, the nine S1 to S3 scenarios at 30, 50 and 70% AVs (quick, seed 42) and the `make_periodic` ring. The four that do not, B1_baseline and B2 at 30, 50 and 70% AVs, run no platoons. This decision alone already moves the same 11. The golden is re-recorded: 49 of 53 values move. Formations 392 to 197, destination splits 140 to 40 (39 with this decision alone: the old count was inflated by the loop), size-one dissolutions 167 to 37, merges 77 to 17, joins 105, mean platoon size 2.50 to 2.71, m-bar 1.477 to 1.555, throughput 6,160 to 6,173 veh/h, delay 6.14 to 5.05 s. Any paper-odca-platoon number made with the old code (the freeway S1 to S3 runs, the demand sweep, the ring runs) is a number of the old rule.

**Replaces.** D-2026-11-05-1 in part. Not in 0.2.0, which does not contain platooning at all; it goes with the next release. **Cited by.** `odca/platoon/controller.py`, `tests/test_platoon_formation.py`.

## D-2026-11-08-4: ring distances in the platoon rules

**What.** On a ring, dcp compares two destinations by the shorter way round, and the shared path is taken from the rear vehicle (the formation candidate) forward to the exit it reaches first.

**Evidence.** Kerem, 2026-11-08, relayed by Claudine, accepting A-2026-11-08-3: "fine".

**Replaces.** none. **Cited by.** `odca/platoon/controller.py`.

## D-2026-11-08-3: `make_periodic` alone stays an open road with joined links

**What.** `Lane.make_periodic` keeps its meaning: links only, open-road distances and exits. Ring distances and exits come only with `NetworkConfig.ring`, so the papers' fundamental-diagram rings do not move.

**Evidence.** Kerem, 2026-11-08, relayed by Claudine, accepting A-2026-11-08-2: "fine".

**Replaces.** none. **Cited by.** `odca/infrastructure/lane.py`, `tests/test_ring.py`.

## D-2026-11-08-2: a lap limit for a missed ring exit

**What.** `NetworkConfig.missed_exit_laps: int = 1`, read only on a ring. Each time a vehicle moves on from its exit cell outside the exit lane it counts a miss of that exit (and one `missed_exits`); while its misses of that exit are at most `missed_exit_laps` it drives another lap to it, and at the next miss it heads for the nearest other exit ahead around the ring (ties by name), whose own count starts at 0. With the default 1: one more lap, then the next exit. With 0: the next exit at the first miss. A ring with a single exit keeps that exit. `Freeway` refuses a negative value. The run's config echo gains `missed_exit_laps: 1`.

**Evidence.** Kerem, 2026-11-08, relayed by Claudine, correcting A-2026-11-08-1 (unlimited laps to the same exit): "add max number of laps before taking the next exit defaulting to 1". Tests: `tests/test_ring.py` (default: cell 50 missed twice, then exit at cell 100; 0: missed once, then exit at cell 100; -1 refused). Neutrality as for D-2026-11-08-1: the same 43 runs give identical digests with the ring off.

**Replaces.** D-2026-11-08-1 in part (its unlimited laps). **Cited by.** `odca/params.py`, `odca/infrastructure/freeway.py`, `odca/entity/vehicle.py`, `tests/test_ring.py`, `tests/output_digest.py`.

## D-2026-11-08-1: ring roads with exits, off by default

**What.** `NetworkConfig.ring: bool = False`. With it on, `Freeway` calls `make_periodic` on every lane, so cell positions wrap; `Lane.ring` says so to the code that measures. Two measures carry the ring: `Lane.cells_ahead(from, to)` (`to - from` on an open road, `(to - from) mod num_cells` on a ring) and `Lane.spacing(behind, ahead)` (the size of the index difference on an open road, forward around the ring on a ring). `Vehicle.cells_to_destination()` is `cells_ahead(cell, destination cell)`: the vehicle leaves at 1 (or 0 after a late lane change into the exit lane, as on a freeway) and is past its exit below 0 on an open road; on a ring it is 0 to num_cells - 1, so an exit is never behind. Every place that took `destination - cell` uses it: arriving, passing an exit, the initial distance, the MLC remaining-distance ratio, the off-ramp stop line (every ring exit is one) and the platoon split look-ahead. On a ring a vehicle that moves on from its exit cell outside the exit lane has missed it: `missed_exits` counts one and the exit is a lap away; there is no retargeting. Lane-change gaps use `spacing`. The platoon controller orders a ring lane's vehicles and platoons front first from the longest empty stretch, so formation and merges work across cell 0; gaps, the clear-between check, the dcp destination distance (the shorter way round), the shared path (from the rear vehicle) and a train's target stretch are taken around the ring.

**Evidence.** Kerem, 2026-11-08, relayed by Claudine: extend odca-des with ring-road support for exits and splits, "We can expand odca. We shouldn't change the original main logic." paper-odca-platoon D-2026-11-08-6 found that the ring the paper builds with `make_periodic` cannot test its destination-split formula: positions do not wrap, so a vehicle whose exit lies past cell 0 leaves at once, and a one-lane ring never records a split. Neutrality: every existing test and golden passes, and `tests/output_digest.py` (every vehicle's trajectory, lane changes and counters, the run counters, platoon statistics and the run config) gives identical digests on the base commit and on this change for every golden run, the 13 paper-odca-platoon scenarios (quick, seed 42) and a `make_periodic` ring with seeded platoons. The one output that changes is a run's config echo (`SimulationResult.config_yaml()`), which gains the line `ring: false`; the digest leaves that line out, and no per-seed JSON or aggregate CSV carries the config.

**Replaces.** none. Not in 0.2.0, which stays as cited; it waits for the next release. **Cited by.** `odca/params.py`, `odca/infrastructure/lane.py`, `odca/infrastructure/freeway.py`, `odca/entity/vehicle.py`, `odca/entity/driver.py`, `odca/platoon/controller.py`, `odca/platoon/platoon.py`, `tests/test_ring.py`, `tests/output_digest.py`.

## D-2026-11-05-6: a platoon changes lanes only toward every member's exit

**What.** `Platoon.toward_every_exit(direction)`: for each member with an exit lane, the lane after the change must be closer to that exit lane than the lane it is in; a member with no exit lane (bound for any lane) does not constrain the change. The leader's lane-change request goes through this rule first, then through the room check of D-2026-11-05-4. A refusal by this rule is `train_lc_refused_exit_side`, one for want of room `train_lc_refused_room`, and a request refused because `train_lane_changes` is off stays `lane_changes_blocked`. `train_lc_attempts_by_size` now counts only the requests that reached the room check, so its ratio to `train_lc_granted_by_size` estimates the contiguous-gap probability per decision. A member whose exit needs another lane leaves the platoon `split_lookahead` cells ahead of it (D-2026-11-05-3) and changes lanes on its own.

**Evidence.** Kerem, 2026-11-05, choosing option B of critic item M3-2 (paper-odca-platoon `review/self/critic_report_03.md`: under option A the leader's own mandatory changes drag the whole platoon toward the leader's exit lane over the whole trip, which biases naive against EMP): "B, but leave the run for sometime else." Relayed by the coordinator session. The paper_odca_platoon golden is re-recorded under it (S3_dcp_70av seed 42 quick: throughput 6,100 to 6,160 veh/h, delay 5.62 to 6.14 s, m-bar 1.440 to 1.477, train lane changes 34 to 3, 1,376 refused for the exit side); the other two goldens do not move.

**Replaces.** D-2026-11-05-4 in part: the room rule stands, the leader's free choice of side does not. **Cited by.** `odca/platoon/platoon.py`, `odca/platoon/driver.py`, `odca/platoon/controller.py`, `tests/test_platoon.py`, `tests/golden/paper_odca_platoon/fingerprint.json`.

## D-2026-11-05-5: m-bar is counted at a section

**What.** `odca.platoon.count_av_units(vehicles, cell, start)` counts the AVs whose first arrival in `cell` (any lane) is at or after `start`, and the AV units among them: each solo AV is one unit, and all members of one platoon (by id, at their crossing time) are one unit. `count_av_units(..., lane_idx)` counts one lane (the lane of the first arrival), and every count also holds the vehicles crossing, so alpha = AVs / vehicles; `section_counts` gives one count per (section, lane) and `pooled` sums counts into (m-bar, alpha); `av_unit_size_at` pools several sections over every lane. Each `PlatoonDriver` logs `(time, platoon id or None)` at every change of membership. Example: a platoon of 5 and 2 solo AVs crossing give 7 AVs, 3 units, m-bar 7/3. The controller's sampled ratio of AVs on the road per unit stays as `avg_av_unit_size_on_road`, and `avg_platoon_size` is the time-averaged size of platoons of two or more.

**Evidence.** paper-odca-platoon `review/self/critic_report_02.md` C2-2: the time average of the on-lane ratio ranks the strategies wrongly; the capacity relation needs the share of units passing a point. Relayed by the paper's coordinator session, 2026-11-05.

**Replaces.** nothing. **Cited by.** `odca/platoon/measures.py`, `tests/test_platoon.py`.

## D-2026-11-05-4: whole-train lane changes, a switch off by default

**What.** `PlatoonConfig.train_lane_changes`, False by default. On: when a leader's decision (the solo driver's MLC or DLC draw) is a lane change, the cells from beside-and-ahead of the tail to beside-and-ahead of the leader in the target lane must be open, empty and unlocked (`Platoon.target_lane_free`); then the change is granted and every follower asks for it, a follower left in another lane asks to move toward the leader's lane; else the leader keeps its lane. Off: a leader's lane change is always refused. Either way no member changes lanes alone, and a member found out of its leader's lane at the next management cycle cuts the platoon (a chain break). The controller logs, per platoon size, the leader's lane-change decisions (attempts) and those granted, so the contiguous-gap probability can be measured per decision. Removal: when no paper sets it, or when both settings stop being compared.

**Evidence.** paper-odca-platoon critic report 01, CR-3c and CR-6d (the frozen code's leader changed lanes alone; `Platoon.can_change_lane` had no caller); critic report 02, R-3: keep whole-platoon lane changes and log attempts and successes per size, so the rerun can test the paper's contiguous-gap model. paper-odca-platoon turns it on.

**Replaces.** nothing. **Cited by.** `odca/params.py` (`PlatoonConfig`), `odca/platoon/driver.py`, `tests/test_platoon.py`.

## D-2026-11-05-3: the platoon is the paper's train

**What.** Against the frozen `code/odca/platoon/` of paper-odca-platoon, which is the starting point: (a) members are ordered front first and the front one leads: it decides speed against the traffic ahead and any lane change; followers drive at the leader's speed plus the spacing to the member ahead beyond the jam spacing (Newell with tau 0), and a leader whose train has a gap drives at most `formation_speed_diff` below its free-flow speed, so a platoon formed with gaps closes up to adjacent cells; (b) a vehicle joins (formation or merge) only within `formation_gap` cells with no other vehicle in between, and a platoon is cut where a vehicle comes between two members or a member is out of the leader's lane; (c) every member but the tail releases a cell at once, the tail keeps tau, so a train of m passes a point in m l / v + tau; (d) a member leaves when its own destination is at most `split_lookahead` cells ahead and it is outside the destination lane, and a member leaving the road leaves the platoon; a destination split is a cut that separates members bound for different destination cells, counted once per destination and platoon line (members with one exit leaving in different cycles count once; emp reads 0 by construction, dcp at most its destinations minus one), a platoon that ends with no member bound elsewhere is an end-of-trip dissolution, and one left with a single member bound elsewhere, or cut by a chain break, is a size-one dissolution; (e) sizes are sampled every platoon dt after the warm-up (paper-odca-platoon D-2026-09-19-5); (f) a rear part cut off a platoon (by a departure or a chain break) inherits the destinations already separated from its line, so destination splits never exceed the line's destinations minus one, and each formation is logged by its size and number of distinct destinations (`formations_by_size_destinations`, keys `m,D`) for the paper's Eq. 9 comparison (critic report 03, P-2). `min_shared_path` applies to every strategy, as in the paper's Algorithm 2 and the frozen code.

**Evidence.** paper-odca-platoon critic report 01, CR-6 (a) leader was the rearmost vehicle, (b) members up to 5 cells apart, (c) an HDV could sit inside a platoon, and CR-2d (each member leaving at its exit counted as a split; the 150-cell destination tolerance tore every platoon carrying through traffic down before off-ramp 3); M-8 (time-averaged size). Relayed by the coordinator session as bug fixes against the paper's own Section 4. My calls inside them are A-2026-11-05-1 and -2.

**Replaces.** the frozen copy's behaviour (never in this package). **Cited by.** `odca/platoon/`, `tests/test_platoon.py`.

## D-2026-11-05-2: the paper-odca-platoon golden

**What.** `tests/golden/paper_odca_platoon/` holds the paper's `config.py`, `configs/` and `scenarios.py`, copied unchanged, and `fingerprint.json` with one run: S3_dcp_70av, seed 42, quick mode (600 s, 60 s warm-up). The fingerprint holds the summary statistics over every vehicle, m-bar at the paper's sections, the platoon statistics (prefixed `platoon_`) and the 9 counters.

**Evidence.** paper-odca-platoon HANDOVER N3 (golden fingerprint of a quick S3_dcp_70av seed-42 run).

**Replaces.** nothing. **Cited by.** `tests/test_golden.py` (collects it).

## D-2026-11-05-1: platooning in the package, off by default

**What.** `odca/platoon/` holds `Platoon` (the ordered members, cut, split, merge, the target cells of a lane change), `PlatoonDriver` (an `AutonomousDriver` that can lead or follow), `PlatoonController` (an `AutonomousController` with the management loop: chain check, splits, formation, merges; strategies naive, emp, dcp) and `measures.py`. `ControllerConfig.platoon: Optional[PlatoonConfig] = None`; with None, `Simulation` builds the plain `AutonomousController` and nothing of `odca.platoon` runs. Core hooks, each neutral with platooning off: `Driver.release_tau` (returns tau; `Vehicle` waits it before releasing a cell and at the exit), `AutonomousController.driver_for` (what `VehicleFactory` calls to build an autonomous driver), `Vehicle.direction_reason` (read-only), `Simulation.seed_platoons` (pre-formed platoons for a fundamental diagram), `SimulationResult.platoons` (None unless platooned). Platooning draws no random number, so no RNG stream is added. Every paper value enters through `PlatoonConfig`, which has no defaults besides `train_lane_changes`.

**Evidence.** `~/Papers/CLAUDE.md` (a capability a paper needs is added to odca-des, off by default; each paper's golden is a test here) and the paper-odca-platoon switch-over (coordinator session, 2026-11-05). Neutrality: `uv run pytest` passes with both earlier goldens unchanged.

**Replaces.** nothing. **Cited by.** `odca/params.py`, `odca/platoon/`, `odca/simulation/engine.py`, `odca/simulation/factory.py`, `odca/entity/controller.py`, `odca/entity/driver.py`, `odca/entity/vehicle.py`.

## D-2026-11-03-1: release 0.2.0

**What.** odca-des 0.2.0 is `main` as of `4f599cd` plus the version bump: `pyproject.toml` says `0.2.0` and `CHANGELOG.md` lists what changed since 0.1.0 (lane-change log with reason, selectable rate rule, driver class from the lane-change config for MOBIL and Gipps runs, two destination rules, vehicles holding several cells, the paper-lc-logistic golden). Both papers that install this folder editable cite 0.2.0, the version their results come from. The release step, after Kerem's OK on this change: merge it, tag `v0.2.0` on the merge commit, publish a GitHub release named `odca-des 0.2.0` from that tag. The Zenodo GitHub link then adds the 0.2.0 version under the concept record 23117203 (the parent of 23117204) with its own version DOI; Zenodo is not touched by hand. The link takes a version's metadata from GitHub unless the repo carries it, so `.zenodo.json` at the repo root holds what Kerem set by hand on the 0.1.0 record: the title, the creator with affiliation and ORCID, MIT, the description naming both manuscripts, and five keywords. Its `version` is bumped with `pyproject.toml` at every release.

**Evidence.** Kerem, 2026-11-03, relayed by Claudine: "Prepare odca-des release 0.2.0", because the ODCA-DES data statement calls 0.1.0 "the version used here" while both papers run current `main`. The paper-odca-des golden (`tests/golden/paper_odca_des/fingerprint.json`) is byte-identical between `v0.1.0` and `main`, and the full suite passes on the bumped tree. How 0.1.0 reached Zenodo: the repo has one webhook, to `zenodo.org/api/hooks/receivers/github/events/`, on `release` events, created 2026-10-03 07:25:19 UTC, and the `v0.1.0` release was published 19 s later (07:25:38), read from GitHub on 2026-11-03. Kerem confirmed it on Zenodo the same day: record 23117204 (concept 23117203) holds the file `kdemirtas/odca-des-v0.1.0.zip` and the related identifier "is supplement to https://github.com/kdemirtas/odca-des/tree/v0.1.0", so the GitHub link minted it, at 07:25 UTC; its metadata was edited by hand at 08:24 UTC, which is why the repo now carries that metadata in `.zenodo.json`.

**Replaces.** nothing; it is the new release D-2026-10-03-7 provides for, without re-recorded goldens.

**Cited by.** `pyproject.toml` (`version`), `.zenodo.json`, `CHANGELOG.md` (0.2.0).

## D-2026-10-04-1: two unattended calls of 2026-10-03 stand

**What.** Accepted as made: A-2026-10-03-1 (The lane-change log (`Vehicle.lane_changes`) is always written, with no config switch, and a lane-change request without a reason is an error); A-2026-10-03-2 (The human driver class of a run is chosen by the type of its `lane_change` config: a `HumanDriver` subclass registers itself for a lane-change family member (`lane_change).

**Evidence.** Kerem, 2026-10-04, in the paper-lc-logistic session: "all assumptions ok", "accepted". The entries they back keep standing: D-2026-10-03-1 and D-2026-10-03-3.

**Replaces.** nothing.

**Cited by.** `odca/entity/vehicle.py`, `odca/entity/driver.py`.

## D-2026-10-03-10: no long vehicle with the off-ramp stop line, for now

**What.** `Vehicle` refuses a config of length above 1 whose driver has `stops_for_offramp` on, with an error that names both. The two rules block each other: a long vehicle whose front lands on the stop line right after a lane change has its body in two lanes, the stop line forbids the forward move and D-2026-10-03-9 forbids the next lane change, and neither lifts. BACKLOG B17 holds the work of letting them run together.

**Evidence.** The correctness review of N1, 2026-10-03: length 3, three lanes, exit in lane 1, the vehicle changes from lane 3 to lane 2 onto the stop line and waits forever with its cells locked. Kerem chose "Refuse the combination for now" over exempting the held vehicle from D-2026-10-03-9 and over letting the body finish past the stop line. No paper runs both: paper-lc-logistic has `stops_for_offramp` on at length 1.

**Replaces.** nothing.

**Cited by.** `odca/entity/vehicle.py` (`Vehicle.__init__`), `tests/test_vehicle_length.py`, `BACKLOG.md` (B17).

## D-2026-10-03-9: one lane change at a time, and the body drives out behind the front

**What.** Two rules for a vehicle longer than one cell. It does not start another lane change while its body is still in two lanes, so the body stays on one path and the gap check never has to look past the vehicle's own cells. At the exit its travel time ends when the front reaches the destination, as for a one-cell vehicle; the body cells are then left one crossing time apart, at the vehicle's speed and no slower than `escape_speed`, and each cell's lock opens tau later.

**Evidence.** Kerem, 2026-10-03, on the row as reported at the end of N1: "assumption accepted". `tests/test_vehicle_length.py`: the change back to lane 1, asked for at once, waits until the front is at least 3 cells into lane 2; after the 3-cell vehicle has driven out no cell is marked or locked.

**Replaces.** nothing.

**Cited by.** `odca/entity/vehicle.py` (`_target_cell`, `_drive_body_out`).

## D-2026-10-03-8: a vehicle holds as many cells as its length

**What.** `VehicleConfig` gains `length`, in cells, default 1. A vehicle holds every cell from its front to its rear. Moving is what it is today at the front: the front asks for the next cell and takes it. The cell given up is the rear one, so the body follows the path the front took. A lane change is the same move sideways: the front takes the diagonal cell in the next lane, which is the only cell that has to be free, and the vehicle holds cells in both lanes until its rear has crossed. Example: a 3-cell bus with its front in lane 1 cell 50 (body in 48, 49, 50) takes lane 2 cell 51, then holds lane 1 cells 49, 50 and lane 2 cell 51, then lane 1 cell 50 and lane 2 cells 51, 52, then lane 2 cells 51 to 53. The length is one value for all human-driven vehicles and one for all autonomous ones; cars and buses in one run is BACKLOG B16.

**Evidence.** Kerem, 2026-10-03: idea I1 ("add vehicle lengths and let a single vehicle hold multiple cells at the same time ... both the rear and front position") and idea I3 ("a vehicle's front seizes a cell but its rear releases it with delay"), recorded during the paper-lc-logistic rerun after 66% of refused gap checks were traced to a cell still locked by the vehicle that had just left it. At the design gate he chose "Body follows the front" over a whole-body shift needing `length` free cells and over no lane changes for long vehicles, and "Length on the two configs only" over vehicle classes with shares in the same task. The code as read on `a22ce6f`: a length-1 vehicle already takes the next cell at its front and releases the cell behind tau later (`_advance_to`, `_delayed_release`), so length 1 is the present rule.

**What moved.** Nothing yet: docs only. The implementation (HANDOVER N1, T1) must leave every golden unchanged at length 1.

**Replaces.** nothing.

**Cited by.** `HANDOVER.md` NEXT (N1), `BACKLOG.md` (B16), `IDEAS.md` (I1, I3).

## D-2026-10-03-7: one main

**What.** A core change is built on `main`, behind a default that leaves every paper's golden unchanged. There is no second long-lived line of development. A paper that must not move installs a tag: `v0.1.0` at `23bbe99` is what paper-odca-des cites. A change that cannot keep the goldens is a new release, with the goldens re-recorded under a decision of its own.

**Evidence.** Kerem, 2026-10-03, on promoting idea I1: "Next but this can lead to two mains. One main in this direction since this is a core change", then, after the worked case (one bug fixed once on one `main`, twice on two lines that have drifted apart): "Agreed, 1 main".

**Replaces.** nothing; it applies the off-by-default rule of paper-odca-des:D-2026-09-19-6 to core changes.

**Cited by.** `HANDOVER.md` NEXT (N1).

## D-2026-10-03-6: a stop line ahead of the off-ramp

**What.** With `DriverConfig.stops_for_offramp` on, `Driver.offramp_stop_distance()` gives the cells to the vehicle's off-ramp while it is outside the exit lane, less one per lane still to cross after the first (a lane change moves one cell forward). `evaluate_speed` brakes for it as for a blocked cell. `Driver.held_at_offramp()` is true at the line when the cell toward the exit lane exists and is open: `Vehicle._resolve_next_target` then holds the vehicle, the stopped vehicle tries the lateral move as it does at a blockage, the logistic mandatory probability is 1, and its merge priority counts from that moment. Before the line the curve decides as everywhere. Off by default, so every other golden is unchanged.

**Evidence.** paper-lc-logistic, seed 42, all-automated fleet, 1500 s: off-ramp vehicles that missed their ramp 16.7% without, 0.7% with the line at the ramp for every vehicle, 0.0% with the line set back per lane; human fleet 9.3% to 0.0%. Without it a refused vehicle drives past at free-flow speed: median 110 mandatory requests and 56 refused gap checks before the miss, 95% of checks refused because the cell beside was held or still locked. Cost, 1800 s, seed 42, throughput (veh/h) and mean delay (s), neither rule / line alone / both: human fleet 5952, 152 / 5786, 162 / 6041, 137; half automated 7003, 17 / 7013, 37 / 6977, 15. The line alone queues traffic behind held vehicles; with D-2026-10-03-5 on few vehicles reach it. `tests/test_destination_rules.py`.

**Replaces.** nothing.

**Cited by.** `odca/params.py`, `odca/entity/driver.py` (`offramp_stop_distance`, `held_at_offramp`), `odca/entity/vehicle.py` (`_resolve_next_target`).

## D-2026-10-03-5: a discretionary change does not lead away from the exit near the exit

**What.** With `LogisticLaneChangeConfig.dlc_keeps_destination` on, `HumanDriver._dlc_direction` multiplies the probability of a discretionary change into a lane further from the destination lane by 1 - P_MLC(r, n + 1), the mandatory curve the vehicle would face after it. No new parameter. Off by default.

**Evidence.** paper-lc-logistic, seed 42, human fleet: 51 of 55 vehicles that missed their off-ramp had been in the exit lane and left it by a discretionary change (one at 19 cells before the ramp); a vehicle in its exit lane needs 0 mandatory changes, so nothing weighed the exit. With the rule, 1500 s: off-ramp missed 9.3% to 2.9%, through vehicles ending in another lane 16.7% to 5.8%, lane changes 22,467 to 14,548, throughput 5877 to 6057 veh/h. `tests/test_destination_rules.py`.

**Replaces.** nothing.

**Cited by.** `odca/params.py`, `odca/entity/driver.py` (`_keeps_destination_weight`).

## D-2026-10-03-4: the rate rule is selectable

**What.** `LogisticLaneChangeConfig.rate_rule` is `distance` by default and may be `second` or `evaluation`; any other value is refused when the config is built. `odca.models.lane_changing.rate.exposures(rule, elapsed, reference_distances)` returns the exposure of the mandatory and of the discretionary curve for one evaluation, and `Driver.evaluate_direction` uses it. Under `evaluation` the exposure is 1 at every evaluation, the first included, so the curve's value is applied as it is.

**Evidence.** paper-lc-logistic presents the rate rule as a contribution and needs the two alternatives of `docs/lane-change-rate.md` as comparison runs (its D-2026-10-03-5, Kerem). The default is the rule of D-2026-09-19-22, so every golden is unchanged (full suite, this PR). `tests/test_rate_rule.py`: the exposures per rule, and a 10 Hz driver changing lanes more often per evaluation than per distance.

**Replaces.** nothing; extends D-2026-09-19-22.

**Cited by.** `odca/params.py` (`LogisticLaneChangeConfig`), `odca/models/lane_changing/rate.py`.

## D-2026-10-03-3: the lane-change model in the config picks the human driver class

**What.** `HumanDriver.lane_change_config` is `None` on the base class; a subclass sets it to a `BaseLaneChangeConfig` family member and is registered under it when the class is created. `HumanDriver.class_for(cfg)` returns `HumanDriver` for the logistic config, the subclass registered for the config's class (or a class it derives from) otherwise, and raises when there is none, so a model whose module was not imported cannot run as logistic by accident; `VehicleFactory.build` calls it. A paper defines its model as a family member plus a driver subclass in its own code; nothing in `odca` imports it. The paper-lc-logistic golden gains `mobil_hdv_seed42` and `gipps_hdv_seed42`.

**Evidence.** paper-lc-logistic compares the logistic model with MOBIL and Gipps and used to overwrite `Vehicle._evaluate_direction` at run time, a method this package does not have. Chosen over a `Simulation(cfg, human_driver=...)` argument because the saved config then still reruns the run. Made unattended, row A-2026-10-03-2. Proof: the two logistic fingerprints and all 24 paper_odca_des fingerprints unchanged; `tests/test_drivers.py::test_a_lane_change_model_picks_its_driver_class`; full suite 109 passed, 3 skipped. `tests/test_params.py` now refuses `no_such_model` where it refused `gipps`, which that paper's golden registers.

**Replaces.** nothing.

**Cited by.** `odca/entity/driver.py` (`HumanDriver`).

## D-2026-10-03-2: the paper-lc-logistic golden

**What.** `tests/golden/paper_lc_logistic/` holds that paper's `config.py`, `configs/` and `scenarios.py`, copied unchanged from its `code/`, and `fingerprint.json` for two runs: `logistic_hdv_seed42` and `logistic_mixed50_seed42`, 300 s with a 30 s warm-up. The stats carry `total_lc`, `total_mlc` and `total_dlc` from the lane-change log (D-2026-10-03-1) beside the summary statistics. That paper's MOBIL and Gipps runs join when it moves them onto the package.

**Evidence.** Recorded with `uv run pytest tests/test_golden.py -k paper_lc_logistic --write-golden`, then passed twice in separate processes (2 passed each). In both runs MLC plus DLC equals the total. The paper_odca_des fingerprint is unchanged (full suite, this PR).

**Replaces.** nothing.

**Cited by.** `tests/golden/paper_lc_logistic/`; paper-lc-logistic `code/scenarios.py`.

## D-2026-10-03-1: lane changes are logged with their reason

**What.** `Vehicle.lane_changes` is a list of `LaneChangeRecord` (time, cell left, from lane, to lane, `LaneChangeReason`: blockage, destination, or discretionary), appended where the lane change is counted. `request_direction(direction, reason)` raises on a lateral direction without a reason, so a lane change with no kind cannot exist. There is no switch: the log is always written.

**Evidence.** paper-lc-logistic reports mandatory and discretionary counts separately and its frozen copy logged events with a type that could be missing (its D-2026-04-21-1 patched a table for that). The call was made unattended in that paper's `/orchestrate` run and is row A-2026-10-03-1 here. Every existing golden passes unchanged; `tests/test_drivers.py` covers the record and the refusal.

**Replaces.** nothing.

**Cited by.** `odca/entity/vehicle.py` (`LaneChangeRecord`).

## D-2026-10-02-6: the lock opens after tau; the follower's arrival is what waits

**What.** D-2026-10-02-4 kept a cell locked for the later of tau and the crossing time. That removed two vehicles in one cell and also made every headway below 1/tau equal to two crossing times instead of tau plus one, in steady traffic too, where no overlap ever happened. Now `_delayed_release` opens the lock tau after the next cell is taken, as before 2026-10-02, and `_wait_until_left` holds a vehicle at the boundary of a cell it has locked while another vehicle is still in it, in `_advance_to` and at placement in the origin cell. Between two vehicles at the same speed the wait is zero.

**Evidence.** Kerem, 2026-10-02, in paper-odca-des after the worked case (two human drivers at 0.25 cells/s: 5.5 s by Newell, 8 s under D-2026-10-02-4): "Option 2, with the full run at night time not now." Ring road, median flow over the triangle, deterministic drivers, D-2026-10-02-4 against this rule: 0.81 against 0.88 at 19 veh/km, 0.82 against 0.91 at 67, 0.81 against 0.99 at 100, 0.41 against 1.00 at 120. Overlaps: 0 in 12 quick golden runs (S1, S4, BN_0av, BN_30av, seeds 1 to 3, 3.6 million passages). `tests/test_invariants.py`: four tests pass, one new (two vehicles at 0.2 cells/s keep tau + d / v exactly).

**What moved.** `fingerprint.json` re-recorded, 24 runs: 350 of 508 values. Means over three seeds, before to after: S1 throughput 3,107 to 3,204 veh/h, delay 23.6 to 22.8 s; S2 3,467 to 3,498, 19.8 to 18.3; S3 3,836 to 3,836, 12.5 to 12.8; S4 4,111 to 4,133, 7.1 to 7.4; BN_0av 2,462 to 2,511, 73.0 to 70.6; BN_30av 2,998 to 3,016, 41.3 to 39.2; BN_50av 3,480 to 3,462, 11.5 to 12.5; BN_70av 3,516 to 3,516, 4.6 to 4.5. paper-odca-des reruns its 124 jobs under this rule before it quotes any number.

**Replaces.** D-2026-10-02-4.

**Cited by.** `odca/entity/vehicle.py` (`_delayed_release`, `_wait_until_left`), `odca/analysis/metrics.py` (`cells_locked`), `tests/test_invariants.py`, `ARCHITECTURE.md` (Invariant 1).

## D-2026-10-02-5: `edie_fd_points` takes one `SpaceTimeRegion`

**What.** A frozen dataclass `SpaceTimeRegion(first_cell, end_cell, start_time, end_time, num_lanes=1)` in `odca/analysis/metrics.py`, `end_cell` exclusive, and `edie_fd_points(vehicles, region, interval=20.0)`. The five values it replaces were `region_lo`, `region_hi`, `warmup`, `duration` and `num_lanes`.

**Evidence.** Kerem, 2026-10-02, chose "One SpaceTimeRegion" over a road section plus a time window and over leaving the signature at 7. The review gate flagged 7 parameters against the limit of 6. On an S1 quick run (150 s, cells 100 to 300, four lanes, 20 s windows) the old and the new call return identical lists, six points. The three callers, all in paper-odca-des (its scripts run_demand_sweep, diagnose_fd_capacity and run_bottleneck under code/), are edited in that repo in the same pass.

**Replaces.** nothing.

**Cited by.** `odca/analysis/metrics.py` (`SpaceTimeRegion`), `ARCHITECTURE.md` (Core types).

## D-2026-10-02-4: a cell is not released while its vehicle is still in it

**What.** `Vehicle._delayed_release` opens a cell's lock tau seconds after the vehicle takes the next cell, as before, but waits for the vehicle to leave the cell when the crossing takes longer than tau. At speeds above 1/tau nothing changes, so the headway floor tau + d / v_max and the 2,127 veh/h it implies stay. Below it, the vehicle behind can no longer arrive in a cell that still holds one.

**Evidence.** Kerem, 2026-10-02: "agree with your narrower idea", after asking why the delay does not start when the vehicle leaves. Found while writing the test for invariant 1: in the 24 golden runs 2,896 of 7,415,365 cell passages had a second vehicle arrive before the first had left (S1 246 of 776,098; the bottleneck with no AVs 1,434 of 930,352), the first one hidden from `find_leader` and `accepts_gap` meanwhile. Starting the delay at leaving removes them too but adds one crossing time to every headway (floor 1.692 s to 1.885 s) and lowered throughput in seven of eight scenarios, so it was not taken. `docs/cell-overlap.md` has the case, both measurements and the table.

**What moved.** `fingerprint.json` re-recorded, 24 runs: 348 of 504 values move, every trip statistic and every counter except controller updates and patience failures. Means over three seeds, before to after: S1 throughput 3,204 to 3,107 veh/h, delay 24.4 to 23.6 s; S2 3,449 to 3,467, 19.0 to 19.8; S3 3,853 to 3,836, 13.2 to 12.5; S4 4,156 to 4,111, 8.0 to 7.1; BN_0av 2,418 to 2,462, 74.4 to 73.0; BN_30av 3,029 to 2,998, 40.1 to 41.3; BN_50av 3,451 to 3,480, 12.6 to 11.5; BN_70av 3,520 to 3,516, 4.6 to 4.6. No consistent direction; three seeds of 300 to 600 s do not separate an effect from reordered draws. paper-odca-des has to rerun its 124 jobs before it quotes any number again.

**Replaces.** nothing.

**Cited by.** `odca/entity/vehicle.py` (`_delayed_release`), `odca/analysis/metrics.py` (`cells_locked`, which reads the release time the same way), `tests/test_invariants.py`, `ARCHITECTURE.md` (Invariants 1 and 2).

## D-2026-10-02-3: the per-seed JSON reader refuses a file with a key missing

**What.** `RunRecord.from_json` requires all seven keys of the per-seed JSON contract (`label`, `av_penetration`, `seed`, `hdv_action_interval`, `av_action_interval`, `stats`, `counters`). A file missing one is refused, the error naming the file and the key. Nothing is filled in.

**Evidence.** Kerem, 2026-10-02, chose "Strict" in the `/architect` retrofit. `odca/experiment/records.py` (`from_json`) reads `hdv_action_interval` with a default of 1.0 and `stats` and `counters` with `{}`, so a file without the interval would be grouped with the 1.0 s runs and one without stats would drop out of every mean without a word; `ARCHITECTURE.md` already called the reader strict, and `tests/test_experiment.py` covers a duplicate and unparseable JSON but no missing key. All 180 per-seed files under `paper-odca-des/code/output` carry `hdv_action_interval` today, so nothing on disk is refused.

**Replaces.** nothing.

**Cited by.** `ARCHITECTURE.md` (Data contracts); `HANDOVER.md` NEXT 1 until the code does.

## D-2026-10-02-2: the rear gap scan reads `look_behind`

**What.** `Driver.accepts_gap` looks for the follower in the target lane within `look_behind` cells and for the leader within `look_ahead` cells. `look_behind` stays a `DriverConfig` field.

**Evidence.** Kerem, 2026-10-02, chose "Use it" in the `/architect` retrofit. `odca/entity/driver.py` (line 229) calls `target.find_follower(self.look_ahead)`, and no module reads `look_behind`, which `odca/params.py` (line 111) declares as "cells scanned backward" and both package YAMLs set (10 human, 12 autonomous). The two ranges are equal in both YAMLs, so the golden does not move.

**Replaces.** nothing.

**Cited by.** `ARCHITECTURE.md` (Core types); `HANDOVER.md` NEXT 2 until the code does.

## D-2026-10-02-1: `dlc_requires_advantage` goes at the last switch-over

**What.** The flag of D-2026-09-22-1 lives until `paper-lc-logistic`, `paper-odca-platoon` and `paper-odca-adaptive-platoon` have all switched onto this package. At that point discretionary lane changing only toward a faster lane becomes the one rule and the flag is deleted, unless one of those papers has recorded, in its own ledger, that it needs the old rule.

**Evidence.** Kerem, 2026-10-02, chose "At last switch-over" in the `/architect` retrofit. The repo rule "no switch without a decision" asks every flag for the date it may be removed, and D-2026-09-22-1 gave none. The flag is off by default while paper-odca-des and its golden run with it on (D-2026-09-22-3, which calls it the fixed rule); the three frozen copies still run the old rule.

**Replaces.** nothing; gives D-2026-09-22-1 its removal date.

**Cited by.** `ARCHITECTURE.md` (Core types); `BACKLOG.md` B13.

## D-2026-09-22-3: the golden follows the paper onto the fixed lane-change rule

**What.** `tests/golden/paper_odca_des/configs/simulation.yaml` overrides `hdv_driver` with `_base_: odca://hdv_driver.yaml` and `lane_change.dlc_requires_advantage: true`, exactly as the paper's `code/configs/simulation.yaml` does (paper-odca-des D-2026-09-22-5), so the golden fingerprints the setup the paper reports. Re-recorded with `uv run pytest tests/test_golden.py --write-golden`, 25 passed in 5 min 43 s.

**What moved.** 352 of the 508 leaves of `fingerprint.json`: in every one of the 24 runs the SimPy events, speed and car-following evaluations, slowdowns, lane changes and gap rejections, and the trip statistics (travel time, delay, lane changes per km, cells held, origin wait); in 22 runs completed count and throughput, in 11 the never-entered count, in 10 the missed exits. Unchanged, 156: seeds, penetrations, action intervals, controller updates, and patience failures (zero before and after). Means over the three seeds per scenario, before to after: S1_baseline: lane changes per vehicle-km 1.90 to 1.50, throughput 3,044 to 3,204 veh/h, delay 26.1 to 24.4 s; S2_low_av: lane changes per vehicle-km 1.51 to 1.20, throughput 3,333 to 3,449 veh/h, delay 21.5 to 19.0 s; S3_med_av: lane changes per vehicle-km 1.13 to 0.86, throughput 3,760 to 3,853 veh/h, delay 14.2 to 13.2 s; S4_high_av: lane changes per vehicle-km 0.73 to 0.57, throughput 4,102 to 4,156 veh/h, delay 8.4 to 8.0 s; BN_0av: lane changes per vehicle-km 0.99 to 0.68, throughput 2,440 to 2,418 veh/h, delay 73.7 to 74.4 s; BN_30av: lane changes per vehicle-km 0.82 to 0.61, throughput 3,013 to 3,029 veh/h, delay 39.7 to 40.1 s; BN_50av: lane changes per vehicle-km 0.55 to 0.38, throughput 3,444 to 3,451 veh/h, delay 13.4 to 12.6 s; BN_70av: lane changes per vehicle-km 0.34 to 0.21, throughput 3,502 to 3,520 veh/h, delay 5.3 to 4.6 s.

**Evidence.** The rerun of the paper's 124 jobs under the same flag (paper-odca-des HANDOVER NEXT 1, finished 2026-09-22 19:53, 0 failed) and its restated manuscript; the fingerprint diff above.

**Replaces.** nothing; extends D-2026-09-22-1 (the flag) and D-2026-09-22-2 (the vehicles list) to the recorded golden.

**Cited by.** `tests/golden/paper_odca_des/configs/simulation.yaml`.

## D-2026-09-22-2: the golden counts the vehicles that never got on

**What.** `tests/golden/paper_odca_des/scenarios.py` hands `summary_statistics` the run's `vehicles`, every vehicle the run created, instead of `completed_vehicles`. The function filters to the completed ones itself for every trip statistic and counts `num_never_entered` over the whole list (D-2026-09-20-5); given only the completed vehicles it reported 0 for every run. The fingerprint is re-recorded: in the 24 runs only `num_never_entered` moves, from 0 to between 6 and 28, and every other stat and counter is identical. The paper's runners make the same change in the same session (paper-odca-des `code/run.py`, `run_experiments.py`, `run_bottleneck.py`, `run_incident.py`) and add the two lane-change failure counters of D-2026-09-20-12 to what they aggregate.

**Evidence.** The docstring of `summary_statistics` ("counted over every vehicle rather than the completed ones") against the four call sites that passed the completed list; `uv run pytest tests/test_golden.py`, 25 passed, on the re-recorded fingerprint.

**Replaces.** nothing.

**Cited by.** `tests/golden/paper_odca_des/scenarios.py`; paper-odca-des HANDOVER NEXT 2.

## D-2026-09-22-1: discretionary lane changes only toward a faster lane, as a flag

**What.** `dlc_requires_advantage` on `BaseLaneChangeConfig`, `False` by default. When set, the discretionary curve is evaluated only toward a neighbouring lane that is faster than the current one, so a lane with no speed advantage is never a candidate and the logistic curve's 0.047 per second at zero advantage stops firing. This is option B of `docs/lane-change-rate.md`.

**Evidence.** Kerem, 2026-09-22 ("isn't there a 3rd way? fix it?", then option 1), from paper-odca-des. `docs/lane-change-rate.md`: S1, 900 s, seed 1, 1.94 lane changes per vehicle-km with the rule against 2.27 without. PR #21: off by default, the full suite passed (90 tests) and every golden was unchanged. This body was written on 2026-10-02 from the table row and PR #21, which had recorded the decision without one.

**Replaces.** nothing.

**Cited by.** `odca/params.py` (`BaseLaneChangeConfig`), `odca/entity/driver.py` (`_dlc_direction`); removal date in D-2026-10-02-1.

## D-2026-09-20-20: the model stays first order, with no acceleration bound

**What.** A vehicle has no `max_accel` and no `max_decel`. Its speed is whatever the spacing rule gives it, taken immediately. This entry exists because the opposite was built, measured and removed on the same day, and the question is worth not reopening.

**Why not bound deceleration.** Newell's spacing rule already prescribes it, and prescribes more of it than any plausible bound. With tau = 1.5 s and a jam spacing of 1 cell, a vehicle at 5 cells behind a stopped leader is told to hold 2.67 cells/s and to be at zero by the time the spacing is 1 cell, which is 0.89 cells/s^2 (6.7 m/s^2) over those 4 cells; a vehicle meeting a stopped queue 10 cells ahead at free flow is told to shed 5.2 cells/s over 9 cells, which is 1.5 cells/s^2 (11.3 m/s^2). A bound of 0.5 cells/s^2 does not soften that, it contradicts it: the vehicle cannot slow as told, arrives at the leader's cell still moving, and the resource protocol stops it dead anyway. Measured on S1, seed 1, against the unbounded model: completed trips 5,389 to 4,057 (-24.7%), origin wait 77.7 s to 426.3 s (+449%), cells held 4.08 to 5.06 (+24.1%). Delay and travel time fell only because a quarter of the demand never entered the network.

**Why not bound acceleration alone.** It is consistent with the spacing rule, which sets a ceiling that a slower vehicle never violates, and that is the argument that was made for it. It is not consistent as a vehicle: the same car would brake at up to 11 m/s^2 and accelerate at 3. A first-order model has no vehicle-dynamics layer at all, and adding one on a single side is half a layer, not a refinement. Kerem's call.

**What the model already does, which is what prompted the whole question.** Deceleration is smooth without any second-order term, because a leader constrains it. From the paradigm figure's own run, the last vehicle approaching the posted zone: 5.02 cells/s at cell 76, then 3.53, 1.99, 1.86, 2.02, reaching the posted 2.00 by cell 90, a slide over 14 cells and about 105 m. The one step in the model is a vehicle leaving the zone with a clear road: 2.00 to 5.20 at a single cell entry, at cell 111. It is a step because nothing is ahead of it to constrain it, not because a parameter is missing. A genuinely second-order model means replacing Newell with Gipps or IDM, which would take the analytic headway result with it.

**Evidence.** Kerem, 2026-09-20: "So, we should add bounded acceleration. We used to have that parameter before. in the PhD. Let's reintroduce it.", then "So now we have a second order model but still use newell's linear model for spacing?", then "Adding acceleration without deceleration is not sound, let's remove it as well." The dissertation's code is not on this machine; the only trace of the old parameter is `accel_rate = 0.8` with `decel_rate` 0.8 and 1.0 in paper-odca-des's `code/plot_car_following.py`, where a scripted leader still uses them, and those are 6.0 and 7.5 m/s^2.

**Replaces.** nothing.

**Cited by.** paper-odca-des `BACKLOG.md` B7 (closed by this), and the sentence in Section 4.3 that says the return to free flow is a single step.

## D-2026-09-20-19: the NaSch baseline can post a speed limit on a cell

**What.** `NaSchConfig` gains `cell_v_max`, a per-cell integer limit, `None` by default. Unset, every cell allows the road-wide `v_max` and the four classical rules are untouched. Set, R1 reads the limit of the cells the vehicle would cross this step instead of `v_max`: `_posted` caps the speed at the current cell's limit and steps it down while any cell it would cross posts less, so no vehicle crosses a cell faster than that cell allows. That is the rule ODCA already follows through `Cell.speed_limit`, so a scenario with a posted zone now means the same thing in both models.

**Why.** paper-odca-des needs the two models in one scenario for its paradigm figure, and the scenario Kerem asked for is a platoon that accelerates, slows at a zone and accelerates again, with the followers repeating the move (paper-odca-des D-2026-09-20-12). Without a per-cell limit the NaSch panel could not be given the same road, and the comparison would have stopped being about representation.

**Evidence.** Kerem, 2026-09-20, choosing the mechanism from three offered: "A posted speed-limit zone". Checked with the field unset and set: unset, the default run is byte-identical to before; set to 2 over cells 80 to 119 with the slowdown off, the maximum speed inside the zone is 2 and outside it is 5.

**Replaces.** nothing; it is the first capability added to the baseline since it was written.

**Cited by.** `odca/baselines/nasch.py`, `code/plot_paradigm_comparison.py` in paper-odca-des.

## D-2026-09-20-18: neighbour links are built once, and a reshaped road relinks
**What.** `Cell` keeps its eight neighbour links (next, previous, left, right and the four
diagonals) as plain slots, filled when the lanes are built. They are not recomputed on read. A road
whose shape changes after construction relinks explicitly: `Lane.make_periodic` for the ring road
used by the fundamental-diagram diagnostic, `Freeway.link_neighbours` otherwise. No script reaches
into `cell._next` any more.
**Evidence.** Kerem, 2026-09-20: "accept it". Every road in the papers is built once and then runs.
Recomputing the links on every read cost about 15 s per S1 run in the neighbour notify lists (code
review B4); after the change, quick-run wall time fell from 7.40 s to 7.17 s in S1 and from 10.34 s
to 8.90 s in S3, best of three on one machine, with the golden 24/24 exact and the ring-road FD
points byte-identical (D-2026-09-19-35). What it gives up: a road that gains or loses lanes during
a run would need either the links back on read or a call to `link_neighbours`. No paper does that;
the closest case, the ring road, is exactly why `make_periodic` exists.
**Replaces.** nothing.
**Cited by.** `odca/infrastructure/cell.py`, `odca/infrastructure/lane.py`,
`odca/infrastructure/freeway.py`.

## D-2026-09-20-17: a taken cell is a refused gap, not a separate failure
**What.** `HumanDriver.accepts_gap` refuses the target cell and counts a rejection in two cases,
under the same counter: the cell already holds a vehicle or its lock is held (`target.vehicle is
not None or target.is_occupied`), and the front or rear gap is smaller than the required one, which
grows from the jam spacing to the safety gap with the closing speed. The check is where the target
cell's own occupant and lock holder are seen at all: `find_leader` and `find_follower` start one
cell away.
**Evidence.** Kerem, 2026-09-20: "accept it". The same counting as the other safety failures: in
both cases the driver wanted the cell and did not take it. Its scale is now visible because the
counter was split today (D-2026-09-20-12): in the 24 golden runs every one of the 306,335 refusals
comes through this check and none through the patience timeout, since a cell refused here is never
requested. Whether the patience path is reachable at all is the open question, BACKLOG B12; this
decision fixes the counting, not that.
**Replaces.** nothing.
**Cited by.** `odca/entity/driver.py` (`accepts_gap`).

## D-2026-09-20-16: the viewers take a result, and the diagram splits by lane
**What.** `odca.viewer` takes one object: `TrafficVisualizer.from_result(result, ...)` for the
pygame playback, `animate_result(result, ...)` for the animation and `plot_trajectories(result,
...)` for the time-space diagram. The result already carries the network, the duration and the top
speed that the old 7 to 11 parameters repeated. In the diagram, a vehicle's consecutive records are
joined into one line while they stay in the same lane, instead of being split wherever more than
2 seconds passed between them, and each lane's lines are drawn as one collection.
**Evidence.** Kerem, 2026-09-20: "accept it". The lane test is exact where the gap test was a
guess: a vehicle that goes lane 1 to lane 2 and back used to be joined into one line by the gap
test, and a vehicle stopped for more than 2 seconds in one lane used to be cut in two. Nothing in
the manuscript depends on it: the viewers are not paper inputs (paper-odca-des D-2026-09-19-9), and
`fig:tsd` comes from `generate_paper_figures.py`. Checked headless when it landed
(D-2026-09-19-34): a pygame frame, an animation GIF and a diagram rendered from an S1 run,
`tests/test_viewer.py` covering the grid, the diagram and the time window at both ends. The old
`cell_range` option was not carried over (no caller), and a window-height bug that used a removed
argument was fixed in the move.
**Replaces.** nothing.
**Cited by.** `odca/viewer/animation.py`, `odca/viewer/playback.py`, `odca/viewer/snapshots.py`.

## D-2026-09-20-15: one experiment kit, one interval
**What.** `odca.experiment` holds what every paper does around a run: `RunRecord` (one per-seed
JSON, keys unchanged, plus the paper's extra keys), `run_once(label, config, measure, prepare)`
(build, prepare, run, time the run alone, measure), `write_run` and `read_runs` (strict JSON, the
same seed twice raises), and `aggregate`, `write_aggregate_csv`, `write_per_seed_csv` in today's
schema and six-decimal format. `odca.analysis.intervals.mean_ci95` is the package's only 95%
interval: a Student t table to 30 degrees of freedom, 1.96 above it. The paper's runners write only
per-seed JSONs; `aggregate_multiseed.py` is their one aggregator (paper-odca-des D-2026-09-19-3).
**Evidence.** Kerem, 2026-09-20: "accept it". Proved neutral when it landed: the five CSVs rebuilt
from the paper's 69 existing per-seed JSONs were byte-identical old against new, and the rewired
runners reproduced the golden stats and counters (D-2026-09-19-33). At the 20 seeds the paper uses,
the table is exact (19 degrees of freedom, t = 2.093). The 1.96 fallback only bites above 30 seeds,
where it narrows an interval slightly (at 40 degrees of freedom the true t is 2.021, about 3%
wider than 1.96); exact quantiles there would mean adding scipy.
**Replaces.** nothing.
**Cited by.** `odca/experiment/records.py`, `odca/experiment/tables.py`,
`odca/analysis/intervals.py`.

## D-2026-09-20-14: a run returns a typed result, not a dict
**What.** `Simulation.run()` returns `SimulationResult`, a frozen dataclass of four things: the
validated `config` it ran with, `vehicles` (those placed at t=0 first, then the generated ones, in
order), `num_generated` (generators only) and `counters`, a frozen `RunCounters`. What can be
derived is derived: `completed_vehicles`, `num_completed`, `num_active_at_end`. `config_yaml()`
writes the config back as YAML, so `Simulation(validate(SimConfig, path))` reruns it. The old
result dict is gone and every caller reads attributes; `asdict(counters)` keeps the per-seed JSON
keys as they were.
**Evidence.** Kerem, 2026-09-20: "accept it". Attribute names follow the old dict keys precisely so
the result files, the figures and the golden read the same, which is how the change was proved
neutral when it landed (D-2026-09-19-32, its golden 24/24 exact). The typed result is also what let
the viewers drop their 7 to 11 parameter lists (D-2026-09-19-34) and what the experiment kit's
`run_once` measures from (D-2026-09-19-33).
**Replaces.** nothing.
**Cited by.** `odca/simulation/result.py`, `odca/simulation/engine.py` (`Simulation.run`).

## D-2026-09-20-13: the autonomous names, `kind`, and one construction path
**What.** Three names as built. `AVController` is `AutonomousController`
(`odca/entity/controller.py`); an `AutonomousDriver` registers with it when constructed and is
decided for at the controller's `dt` rather than running a process of its own. A vehicle's kind is
the string its driver class carries, `vehicle.kind` in `"human"` or `"autonomous"`, replacing the
old `vtype` field. `VehicleFactory.build` is the one place a vehicle is built with its driver, used
by the generators and by `Simulation.seed_vehicles`. The configs keep the short pair, `av_vehicle`,
`av_driver`, `av_penetration`, `hdv_vehicle`, `hdv_driver`, and the manuscript keeps AV and HDV.
**Evidence.** Kerem, 2026-09-20: "accept all three". These are the names he used when the driver
split was designed (D-2026-09-19-24). Shape only: the split kept the golden 24/24 exact. `kind` is
read in five places in the package (pygame viewer, snapshots, the vehicle's string form) and in two
paper scripts, and `run_incident.py` writes it into every trajectory record, so the string is in the
incident result files. Noted and not acted on: the code names the same distinction three ways
(classes and `kind` long, config fields short, manuscript AV and HDV); renaming `av_penetration`
would touch every YAML, every result file and the quoted table columns.
**Replaces.** nothing.
**Cited by.** `odca/entity/controller.py`, `odca/entity/driver.py` (`kind`),
`odca/entity/vehicle.py` (`kind`), `odca/simulation/factory.py`.

## D-2026-09-20-12: the link as the vehicle uses it, and lane-change failures counted apart
**What.** Two halves, one decision. The link: a vehicle may ask its driver to `evaluate_speed()`
and `evaluate_direction()`, whether it `sees_blockage()`, whether it `accepts_gap(cell)`, and its
`merge_priority()` for the resource request, and it reads `tau`, `action_interval` and
`lc_patience`; the driver changes the vehicle only through `set_target_speed` and
`request_direction` (invariant 6). The counters: the vehicle counts moves (lane changes, patience
failures, missed exits), the driver counts decisions (slowdowns, car-following and speed
evaluations, gaps refused). `RunCounters.lc_failures` is no longer a stored field; it is two,
`lc_patience_failures` (from `Vehicle.count_lc_patience_failures`, renamed from
`count_lc_failures`) and `gap_rejections` (from the driver), with `lc_failures` kept as a derived
property for logging. Per-seed JSON therefore carries the two keys instead of the one.
**Evidence.** Kerem, 2026-09-20: "accept all three, and split lc_failures into two keys". Golden
re-recorded under this decision: 24 runs, every stat and every other counter identical, and
`lc_patience_failures + gap_rejections` equal to the old `lc_failures` in all 24, so the split
moved nothing. 86 tests pass. The split's first result: patience failures are 0 in all 24 golden
runs and all 306,335 failures are refused gaps, because `accepts_gap` refuses an occupied or locked
cell before the request is made, leaving the patience timeout reachable only in a same-instant race
(BACKLOG B12).
**Replaces.** nothing.
**Cited by.** `odca/simulation/result.py` (`RunCounters`), `odca/entity/vehicle.py`
(`count_lc_patience_failures`), `odca/entity/driver.py` (`count_gap_rejections`),
`odca/simulation/engine.py` (the run log).

## D-2026-09-20-11: the vehicle constants are config fields, split by who owns them
**What.** What used to be class constants on `Vehicle` are fields with the same values as defaults.
How a vehicle moves goes in `VehicleConfig`: `progressive_speed_threshold` 1.0 cell/s,
`traversal_dt` 0.25 s, `escape_speed` 1.0 cell/s. How a driver decides goes in `DriverConfig`:
`lc_patience` 3.0 s, `min_reeval_ratio` 0.5, `blockage_scan_mult` 3, `min_creep_speed`
0.1 cell/s, `slowdown_min_speed` 0.5 cell/s. The sub-step `traversal_dt` sits with the vehicle, not
as one run-wide value in `SimConfig` as the old HANDOVER had it, because it is how a vehicle crosses
a cell rather than a property of the run.
**Evidence.** Kerem, 2026-09-20: "accept it". Every default is the old constant, so the split moved
no number: the driver split it belongs to (N4, D-2026-09-19-24 and -30) kept the golden 24/24 exact.
**Replaces.** nothing.
**Cited by.** `odca/params.py` (`VehicleConfig`, `DriverConfig`), `odca/entity/vehicle.py`,
`odca/entity/driver.py`.

## D-2026-09-20-10: exposure starts at the first evaluation and the cooldown does not bank it
**What.** `HumanDriver._direction_exposure` returns (0, 0) the first time it is called and stores
the time and position at every call after that. Two consequences, both intended. A vehicle's first
direction evaluation after entering carries no exposure, so `probability_over` gives 0 for any
ordinary curve and only a forced change (p = 1, a blockage right ahead) can fire at that moment.
And an evaluation that happens while the discretionary cooldown is still running still resets the
clock, so the cooldown is a refractory period and the time inside it is not accumulated for the
first evaluation after it ends.
**Evidence.** Kerem, 2026-09-20: "accept both". Nothing has elapsed or been driven before the first
evaluation, so any exposure there would be invented. The cooldown is 10 s and an HDV evaluates at
least once a second, so about ten evaluations fall inside each one. With the reset, the first
evaluation after a cooldown carries roughly 1 s and gives q = 4.7% at zero speed advantage
(P = 0.047 per second); banked, it would carry 10 s and give q = 38.5%. Banking would therefore
raise the discretionary rate, which already stands at about 2.3 changes per vehicle-km in S1, 45%
of them away from the needed lane (`docs/lane-change-rate.md`, paper-odca-des AGENDA open decision).
Scale of the first-evaluation rule: once per vehicle, 107,694 completions over the 20 S1 seeds.
**Replaces.** nothing.
**Cited by.** `odca/entity/driver.py` (`_direction_exposure`, `evaluate_direction`),
`odca/models/lane_changing/rate.py` (`probability_over`).

## D-2026-09-20-9: the exposure references are one free-flow driver-second
**What.** `MLC_REFERENCE_CELLS = 5.2` in `odca/models/lane_changing/mandatory.py` is the distance
unit of the mandatory curve, and the discretionary curve's unit is one second
(`LogisticLaneChangeConfig`). Both are the exposure a free-flow driver accumulates in one second at
v_max = 5.2 cells/s, so `mlc_k`, `mlc_r0`, `dlc_k` and `dlc_v0` keep stating the chance that a
driver acts at one ordinary decision, and `probability_over` converts from there
(q = 1 - (1 - p)^x, D-2026-09-19-22).
**Evidence.** Kerem, 2026-09-20: "accept it and refer to this in the paper to justify why we
selected those parameters." The curves were fitted per decision of a free-flow driver, and a human
driver's action interval is 1.0 s, so a free-flow HDV evaluating once per second sees q = P and a
driver woken far more often in congestion gets the same exposure over the same distance rather than
more attempts. The reference is not a free knob: a reference c times longer leaves behaviour
unchanged only under 1 - P' = (1 - P)^c. paper-odca-des D-2026-09-20-8 puts this in the manuscript.
**Replaces.** nothing.
**Cited by.** `odca/models/lane_changing/mandatory.py` (`MLC_REFERENCE_CELLS`),
`odca/models/lane_changing/rate.py` (`probability_over`), `odca/entity/driver.py`
(`mlc_exposure`), `odca/params.py` (`LogisticLaneChangeConfig`).

## D-2026-09-20-8: the wrong end lane is a missed exit, not a second chance
**What.** At the last cell, a vehicle whose destination names a lane it is not in exits anyway and
`count_missed_exits` goes up by one (`Vehicle._movement_process`). It is the same counter a missed
off-ramp increments, where the vehicle is retargeted to the next off-ramp downstream or to the
segment end (`_retarget_missed_exit`). No vehicle is held on the road, sent around, or dropped from
the results: it leaves, its trip is measured, and the run reports the failure through the counter.
**Evidence.** Kerem, 2026-09-20: "accept it". The dissertation reports these as exit failures
(4.3, "Success Flag"), and the road offers nothing downstream to a vehicle in the last cell. Scale
in the current S1-S4 results, 20 seeds each: missed exits are 16.4% of completions in S1 (17,668 of
107,694), 10.0% in S2, 6.7% in S3 and 5.4% in S4 (6,873 of 128,024), falling as AV share rises and
lane changing gets easier. The counter bundles both kinds, a missed off-ramp and a wrong end lane,
so those percentages are not this rule alone; the per-seed files store only the total.
**Replaces.** nothing.
**Cited by.** `odca/entity/vehicle.py` (`_movement_process`, `_passed_exit`,
`_retarget_missed_exit`), `odca/simulation/result.py` (`RunCounters.missed_exits`).

## D-2026-09-20-7: the any-lane `end` stays for the lane-drop runs
**What.** `DestinationConfig.lane` None means any lane, and `NetworkConfig.corridor` publishes it
as `end` beside `end_lane_<n>`. A vehicle bound for `end` leaves at the downstream edge of the last
cell from whatever lane it is in, so its route asks for no mandatory lane change. The paper's
bottleneck (3 lanes, 600 cells, lane 3 closed from cell 300 to the end, 3,600 veh/h at 1,200 per
lane), incident (4 lanes, 4,500 veh/h at 1,125 per lane, two lanes closed for a while) and
scalability runs use it for their demand and for the vehicles placed at t=0. S1 to S4 use the four
per-lane ends instead (D-2026-09-19-26), which is where the mandatory lane changes come from.
**Evidence.** Kerem, 2026-09-20: "accept it". The bottleneck is why the destination exists: with
per-lane ends, a third of its demand, 1,200 veh/h, would be bound for the end of a lane that is
closed from cell 300 onwards, so those vehicles could never exit. The rejected alternative, per-lane
ends everywhere, would also have moved every bottleneck, incident and scalability number the
manuscript quotes (bottleneck throughput 2,501 veh/h at 0% AV, 3,602 at 70%), which means a rerun
and a restatement, not an edit.
**Replaces.** nothing.
**Cited by.** `odca/params.py` (`DestinationConfig`, `NetworkConfig.corridor`),
`odca/infrastructure/freeway.py` (destination cells per lane), `odca/entity/vehicle.py`
(`destination_lane` None); paper-odca-des `code/run_bottleneck.py`, `run_incident.py`,
`run_scalability.py`.

## D-2026-09-20-6: origins and destinations keep their readable names
**What.** A network names its places in words: origins `mainline_lane_<n>` and `onramp_<k>`,
destinations `offramp_<k>`, `end_lane_<n>` and `end` (`NetworkConfig`, `NetworkConfig.corridor`,
and every scenario YAML a paper keeps). The dissertation's letters (lanes 1 to 4, O1, off-ramps
A to D, F1) stay in the dissertation; a paper that wants to print them maps them in its own text,
and no legend file is added.
**Evidence.** Kerem, 2026-09-20: "accept it, keep the words". The names are dictionary keys and
nothing reads meaning from them, so no number moves and no golden is touched. The manuscript
already names places in words rather than letters: Section 5.1 gives "two on-ramps (lane 1 at
cells 100 and 400), three off-ramps (lane 1 at cells 300, 550 and 750) and one exit per lane at
the segment end", and the geometry figure caption is written the same way. The rejected
alternative, letters in the YAML, would also have meant regenerating the 124 per-seed JSON files
in paper-odca-des, which carry these keys.
**Replaces.** nothing.
**Cited by.** `odca/params.py` (`NetworkConfig`, `NetworkConfig.corridor`); paper-odca-des
`code/configs/network_s1.yaml`, `demand_s1.yaml`, `demo_corridor.yaml`.

## D-2026-09-20-5: report what a vehicle takes from the road, not only what the road does to it

**What.** A vehicle's position is still the cell label, changing at T_arr, and the lock still follows
the delayed release, T_rel(c) = T_acq(c+1) + tau. What changes is that the second half is now
reported, not only modelled. Every `TrajectoryRecord` carries `acquired` (T_acq) beside `time`
(T_arr), the two stamps the protocol already defines, so `summary_statistics` reads three new
numbers off the trajectory with no state kept on the vehicle: `avg_cells_held` (the mean number of
cells a vehicle holds while it drives), `avg_origin_wait` (the time between the generator releasing
it and it getting onto the road) and `num_never_entered` (vehicles that never got on at all, counted
over every vehicle rather than the completed ones). `Vehicle.time_created` is the one new field, the
stamp a trajectory cannot carry because it predates the trip.

**Evidence.** Kerem, 2026-09-20: "We should report both together, a vehicle occupying multiple cells
means those cells can't be seized by others", and, on how to compute it, "TBH, creating everything
from trajectories should be fine." Measured on a 1,200 s run, seed 42: in S1 a vehicle is labelled
in one cell and holds 5.23 of them, in S4 4.89; S1's mean origin wait is 18.9 s with 117 of 2,330
vehicles never admitted, S4's is 0.7 s with none. The trajectory reading was checked against exact
per-cell bookkeeping inside the vehicle and agrees to 0.15%, the remainder being the endpoint cells
(a metered origin, a throttled exit), which are not road cells and are not in the trajectory. The
bookkeeping was then deleted. Golden re-recorded: three keys added, zero values moved, across all
24 runs; 86/86 tests.

⚠️ My reading, not Kerem's words: the manuscript's tables carry none of these numbers yet, because
the per-seed result files were written before the metrics existed. They arrive with the next run
that regenerates those files, which is also what BACKLOG B10 was waiting for.

**Replaces.** nothing; it closes BACKLOG B10, parked this morning.
**Cited by.** `odca/entity/vehicle.py` (`TrajectoryRecord`, `_acquired_at`, `time_created`),
`odca/analysis/metrics.py` (`cells_locked`, `summary_statistics`).

## D-2026-09-20-4: a speed limit takes effect on the cell that posts it

**What.** A vehicle crosses a cell at the speed its driver last chose. When it arrives in a cell
whose speed limit differs from the one it left, `Vehicle._on_cell_change` now calls
`driver.evaluate_speed()` before the trajectory record is written and before the crossing begins, so
the new limit governs that cell. The asynchronous route that used to serve this, `Driver.react_now`
and the `simpy.Interrupt` branch in `HumanDriver._run`, is removed: it woke the driver after the
next crossing had already started, which is the bug, and nothing else called it.

**Evidence.** Kerem, 2026-09-20: "Fix the thing work-zone test revealede. Fix B11 too." Both name
the same finding, from `tests/test_delay.py`. Before: a lone vehicle through a 20-cell work zone
posted at 1.3 cells/s crossed the first slow cell at 5.2 (0.192 s) and the first fast cell after the
zone at 1.3 (0.769 s), so it gained 0.577 s entering and lost 0.577 s leaving, and per-cell clipping
reported the loss as 0.577 s of delay that no other vehicle caused. After: every cell is crossed at
what it posts (1/5.2 at cells 19 and 40, 1/1.3 at cells 20 and 39) and the vehicle's delay is 0.000 s
while its trip is 11.5 s longer than without the zone. Neutral for the papers: no scenario here posts
a limit that varies along the road, so the re-evaluation never fires. Golden 24/24 exact, 86/86 tests.

**Replaces.** nothing; it closes BACKLOG B11, parked the same day.
**Cited by.** `odca/entity/vehicle.py` (`_on_cell_change`), `tests/test_delay.py`.

## D-2026-09-20-3: free flow is per vehicle and per cell

**What.** Three quantities, kept apart: `v_max(n)`, what vehicle n can do; `v_lim(c)`, what cell c
posts; and the free-flow speed `v_f(n, c) = min(v_max(n), v_lim(c))`, what n would hold on c with
no other vehicle in the way. `Vehicle.effective_v_max()` is that quantity, every trajectory record
carries it as `v_free`, and `analysis.metrics.delay` subtracts `l / v_f(n, c)` cell by cell instead
of `l / v_max(n)` throughout. Delay therefore measures what other traffic costs a vehicle: a work
zone changes the free-flow travel time, not the delay. The manuscript uses the same three symbols
(Eq. free_flow_speed and Eq. delay).

**Evidence.** Kerem, 2026-09-20: "I was using v_f and v_max interchangable, but it might be wise to
use one as the speed limit which might be less than v_f for workzone. v_f by the traffic flow
theory definition would stay as the unlimited free flow speed", and "Confirmed on both code and
text change." The readings differ on one unimpeded vehicle crossing a 50-cell work zone posted at
2.6 cells/s on a 6 km segment: trip 163.46 s, old reading 9.62 s of delay, new reading 0.00 s.
They do not differ on anything this paper runs: every cell of S1 to S4, the bottleneck, the
incident and the scalability runs posts 5.2 cells/s and both vehicle types have `v_max` 5.2, so
`min()` changes nothing. Proof: 83/83 tests pass, golden 24/24 exact. New `tests/test_delay.py`:
a work zone lengthens the trip by more than 10 s and adds under 1.2 s of delay, while a leader in
the same zone still causes delay.

⚠️ My reading, not Kerem's words: the test's residual is not noise. A vehicle crosses a cell at the
speed it chose on arriving in the previous one, so a limit change takes effect one cell late at both
ends of a zone. Entering, it gains 0.577 s; leaving, it loses the same, which per-cell clipping
records as delay. Parked as BACKLOG B11; it changes no number in this paper because no scenario
here posts a limit that varies along the road.

**Replaces.** nothing.
**Cited by.** `odca/entity/vehicle.py` (`TrajectoryRecord.v_free`, `effective_v_max`),
`odca/analysis/metrics.py` (`delay`), `tests/test_delay.py`.

## D-2026-09-20-2: the clock starts when the vehicle gets on the road
**What.** `Vehicle.start` sets `time_entered` only after the origin cell is seized, so travel time
and delay cover the road and nothing else. A vehicle that the generator has released but that
cannot get on yet waits invisibly: no metric counts that wait, and a vehicle that never gets on
before the run ends appears in no result file. Kerem asked for the wait to be reported beside
travel time rather than folded into it; that reporting is deferred because no run file carries the
creation time it needs (BACKLOG B10).
**Evidence.** Kerem, 2026-09-20: "report it separately, third reading unless you have to rerun
everything. o.w., accept and go on." Rerunning everything is what it would take: creation time is
not stored on the vehicle, so the probe that measured this had to patch `VehicleFactory.build`, and
adding the metric changes `Vehicle`, `summary_statistics` and the per-seed JSON, which means
regenerating all 124 run files. Measured on a 1,200 s S1 probe: 2,330 vehicles created, 117 never
got on the road, mean wait 21.9 s (median 10.0, 90th percentile 64.7, maximum 105.4), half waited
over 10 s; mean travel time 243.6 s as reported against 262.5 s with the wait added, a difference
of 7.8%. Manuscript tex:974 defines travel time "from entry to exit", which is what the code does.
**Replaces.** nothing.
**Cited by.** `odca/entity/vehicle.py` (`Vehicle.start`).

## D-2026-09-20-1: the vehicles placed at t=0 leave from any lane
**What.** `Simulation.seed_vehicles` gives every placed vehicle the segment-end destination with no lane requirement, the same treatment generated segment-end traffic gets (D-2026-09-19-11). Birth does not change the rule: a vehicle bound for the end of the road leaves from the lane it is in, whether it entered through an origin or started the run on the road.
**Evidence.** Kerem, 2026-09-20: "accepted". Manuscript tex:874 states the rule for segment-end vehicles as a class. The scenarios it touches seed few vehicles: the bottleneck 72 against 1,169 completions in seed 1, the incident 80 against 4,025, so under 6% either way; the readings differ most in the bottleneck, where the alternative would commit a third of the seeded vehicles to the lane that closes.
**Replaces.** nothing.
**Cited by.** `odca/simulation/engine.py` (`seed_vehicles`).

## D-2026-09-19-35: neutral speed-ups from the code review
**What.** `Cell` keeps its eight neighbour links (`next`, `previous`, `left`, `right`, four diagonals) and its occupant as plain slots, set when the lanes are built (`Lane`, `Freeway.link_neighbours`); a road whose shape changes after that relinks (`Lane.make_periodic` for a ring road). `Lane.blocked_count` is kept by the `Cell.blocked` setter, so `find_blockage` answers at once on a lane with no closed cell (S1 to S4 have none). `AutonomousController.active_drivers()` drops drivers whose vehicle has left, in registration order. `metrics.cell_speeds` and `RNGRegistry.get` (unused) are gone.
**Evidence.** Code review 2026-09-19 (`docs/code-review-2026-09-19.md`): top-10 item 9, B1, B4, B5, A24 (A27, typing `Cell` against `Vehicle`, is left out: `infrastructure` never imports `entity`). Golden 24/24 exact; ring-road FD points from the paper's `diagnose_fd_capacity.py` byte-identical against main; `tests/test_infrastructure.py`. Wall time, 300 s quick run, best of 3, same machine: S1 7.40 to 7.17 s, S3 (50% AV) 10.34 to 8.90 s. Made unattended; the review's non-neutral items (B6, B7, B8, B13, C1) are BACKLOG B7 to B9.
**Replaces.** nothing.
**Cited by.** `odca/infrastructure/cell.py`, `lane.py`, `freeway.py`, `odca/entity/controller.py`.

## D-2026-09-19-34: viewers in the package
**What.** `odca.viewer.snapshots` (the one `VehicleSnapshot`, which both paper viewers had copied, and `reconstruct_grid`), `odca.viewer.animation` (`animate_result`, `plot_trajectories`) and `odca.viewer.playback` (`TrafficVisualizer.from_result`), behind the `[viewer]` extra. Each takes a `SimulationResult`, so the 7 to 11 parameter lists go. The paper's `visualize.py` and `animate.py` keep only their command-line options and the S1 run.
**Evidence.** HANDOVER N7, paper-odca-des D-2026-09-19-9. Headless smoke run: a pygame frame, an animation GIF and a time-space diagram rendered from an S1 run; `tests/test_viewer.py` (grid, diagram, time window on both ends of a segment, a headless pygame frame). The `cell_range` option of the old diagram is not carried over (no caller). The window height used the removed `num_lanes` argument; fixed in the move. Signatures chosen unattended: ASSUMPTIONS A-2026-09-19-17.
**Replaces.** nothing.
**Cited by.** `odca/viewer/`.

## D-2026-09-19-33: the experiment kit
**What.** `odca.experiment`: `RunRecord` (one run: label, AV share, seed, the two action intervals, stats, counters, and the paper's extra keys, written as today's per-seed JSON), `run_once(label, config, measure, prepare)` (build, prepare, run, measure; `wall_time_s` times the run alone, where `run_experiments.py` used to include building the simulation), `write_run` and `read_runs` (strict JSON through `numpy_default`; the same run twice raises), `aggregate`, `write_aggregate_csv` and `write_per_seed_csv` (today's schema and six-decimal format). `odca.analysis.intervals.mean_ci95` is the one 95% interval: Student t table to 30 degrees of freedom, 1.96 above, as the paper's copies did. The paper's runners write only per-seed JSONs; `aggregate_multiseed.py` is their only aggregator (paper-odca-des D-2026-09-19-3).
**Evidence.** HANDOVER N6, paper-odca-des D-2026-09-19-9. The five CSVs rebuilt from the paper's 69 existing per-seed JSONs are byte-identical old against new; the rewired runners reproduce the golden stats and counters (S1, S4 and the four bottleneck runs, seed 1, checked by hand); `run_once` with its prepare hook is tested in `tests/test_experiment.py`. Review: extra keys may no longer overwrite a record's own keys. Shape chosen unattended: ASSUMPTIONS A-2026-09-19-16.
**Replaces.** nothing.
**Cited by.** `odca/experiment/`, `odca/analysis/intervals.py`.

## D-2026-09-19-32: a typed run result
**What.** `Simulation.run()` returns `SimulationResult(config, vehicles, num_generated, counters)` from `odca/simulation/result.py`; `completed_vehicles`, `num_completed` and `num_active_at_end` are derived properties, `config_yaml()` writes the validated config so a run can be repeated from its result. `RunCounters` is a frozen dataclass with the eight counters under their old key names, so `asdict(result.counters)` writes the same JSON as before. The result dict is gone; the golden scenarios and every paper runner read attributes.
**Evidence.** HANDOVER N5. Golden 24/24 exact; `test_result_carries_the_config_it_ran_with` round-trips the config through `config_yaml()`; the paper's S1 quick run reproduces the golden values (1.81 lane changes per km, 22.75 s delay, 3080 veh/h). Field names made unattended: ASSUMPTIONS A-2026-09-19-15.
**Replaces.** nothing.
**Cited by.** `odca/simulation/result.py`, `odca/simulation/engine.py` (`Simulation.run`).

## D-2026-09-19-31: one lane-change request, one lane change
**What.** After a lateral move, `Vehicle._advance_to` sets the requested direction back to forward. Before, the request stayed until the driver decided again (1 s for a human, about 5 cells at free flow), so one MLC or DLC decision could make several lane changes in a row, each skipping the cooldown and gap re-evaluation by the driver.
**Evidence.** Found while plotting the demo corridor (paper-odca-des `code/demo_trajectories.py`): 4.4 lane changes per vehicle-km there and 3.9 in S1, half of them away from the lane the vehicle needed. `tests/test_drivers.py::test_one_request_makes_one_lane_change` made 2 changes from one request before the fix. Golden re-recorded: S1 seed 1 lane changes per km 4.98 to 1.81, delay 30.6 to 22.8 s, throughput 2880 to 3080 veh/h, missed exits 57 to 38; S4 seed 1 lane changes per km 2.09 to 0.65; bottleneck runs move less and not all one way: with no AVs, delay rises on two of three seeds (seed 1 80.7 to 84.4 s, seed 3 67.5 to 69.9 s) and falls on seed 2 (69.1 to 66.7 s), within seed spread; a vehicle leaving the closed lane now needs a new decision per lane change instead of riding one request. Full table in STATUS 2026-09-19 (N4b).
**Replaces.** nothing.
**Cited by.** `odca/entity/vehicle.py` (`_advance_to`).

## D-2026-09-19-30: driver split as built
**What.** `Vehicle` keeps the physical side (position, lock, movement, exit, trajectory, move counters) and takes `(env, cfg, driver, origin_cell, destination)`. `Driver` in `odca/entity/driver.py` holds every decision and its state; `HumanDriver` decides in its own process, `AutonomousDriver` registers with `AutonomousController` (`odca/entity/controller.py`, renamed from `AVController`) and acts at its `dt`. `VehicleFactory` (`odca/simulation/factory.py`) builds each vehicle with its driver for the generators and for the vehicles placed at t=0. `HDV`, `AV`, `VehicleType` and `config_kwargs` are gone; reporting reads `vehicle.kind`. The seven class constants become config fields with today's values as defaults: `progressive_speed_threshold`, `traversal_dt`, `escape_speed` in `VehicleConfig`; `lc_patience`, `min_reeval_ratio`, `blockage_scan_mult`, `min_creep_speed`, `slowdown_min_speed` in `DriverConfig`. The vehicle-to-driver calls are the ones it already made: wake, react now (speed-limit change), gap and blockage judgement, and reads of tau, action interval, patience and merge priority.
**Evidence.** Golden fingerprint 24/24 exact; the paper's demand sweep, ring-road FD and car-following scripts give byte-identical output before and after. Made unattended in the orchestrate loop; the calls are ASSUMPTIONS A-2026-09-19-12 to -14, open for Kerem.
**Replaces.** nothing (implements D-2026-09-19-24).
**Cited by.** `odca/entity/vehicle.py`, `odca/entity/driver.py`, `odca/entity/controller.py`, `odca/simulation/factory.py`, `ARCHITECTURE.md` invariant 6.

## D-2026-09-19-29: scenario data belongs to the papers
**What.** The network and demand of a scenario live in the paper's YAML; `SimConfig` requires them
and has defaults only for generic settings (duration, warm-up, seed, controller rate).
**Evidence.** ASSUMPTIONS A-2026-09-19-8, Kerem 2026-09-19: "Assumption OK".
**Replaces.** nothing.
**Cited by.** `odca/params.py` (`SimConfig`), paper-odca-des `code/configs/`.

## D-2026-09-19-28: incidents
**What.** `IncidentConfig` (start, duration, a lane and cell range or an origin or destination
name, and a speed limit, None meaning blocked) in `SimConfig.incidents`; `Incident.run` saves
each cell's state, applies the change, waits the duration and restores it. An origin or
destination can be throttled, not blocked. `odca/infrastructure/incident.py`.
**Evidence.** Kerem, 2026-09-19: "Let's also add Incident or Event Classes which can adjust the
outflow capacity of certain cells or compeletely block them. Since Event is very simpyish, I
would go for the wording Incident. It will just change the state of the cell(s) for a given
amount of time and resolve." paper-odca-des `run_incident.py` now uses it.
**Replaces.** nothing.
**Cited by.** `odca/infrastructure/incident.py`, `tests/test_incidents_and_endpoints.py`.

## D-2026-09-19-27: origin and destination cells
**What.** `OriginCell` and `DestinationCell` subclass `Cell` (`EndpointCell`). An origin has one
origin cell joined to its road cell; a destination has one destination cell per lane it is left
from. Without a speed limit an endpoint is transparent (no time, no lock), so trips run as
before; with one, a vehicle passes it at the limit and holds it tau more, capping flow at
3600 / (tau + 1 / limit) veh/h per lane. `Origin.set_speed_limit`, `Destination.set_speed_limit`.
**Evidence.** Kerem, 2026-09-19: "it would be a better way to model it since we can adjust a
cell's outflow at anytime by its v_max to create artificial bottlenecks at offramps or mainline
ends"; default answered "Transparent: same timing as today". Golden exact against the recording
before the change.
**Replaces.** nothing.
**Cited by.** `odca/infrastructure/cell.py`, `freeway.py`, `Vehicle.start`, `Vehicle._exit`.

## D-2026-09-19-26: named origins and destinations, OD demand in veh/h
**What.** `NetworkConfig` declares `origins` (lane, cell) and `destinations` (cell, lane, None
for any lane) by name; the freeway builds them and refuses unknown names or places off the road.
`SimConfig.demand` gives veh/h per (origin, destination) pair; one generator per pair. A vehicle
reaching the last cell outside its end lane leaves and counts as a missed exit. S1 keeps its
network and per-origin totals; the end-of-segment share of each origin is spread evenly over
`end_lane_1..4`. `NetworkConfig.corridor` gives a ramp-free segment with every lane end and
`end` (any lane).
**Evidence.** Kerem, 2026-09-19: "the way we define demand is stupid ... We should first define
destinations"; "I am leaning towards 2 because I want to introduce some lane changing by starting
from lane 1 and end the stretch at lane 4"; S1 answered "Keep 6 km S1, spread end lanes".
Dissertation 4.1: "The downstream ends of the lanes are destinations A, B, C and D"; 4.1.1: "For
each OD flow, a fixed demand rate is specified, denoted as λ vehicles per hour". Golden: every
run moved; seed 1 S1 lane changes per km 2.09 -> 4.98, delay 29.1 -> 30.6 s.
**Replaces.** D-2026-09-19-11 for S1-S4 (their segment end was any lane).
**Cited by.** `Freeway`, `NetworkConfig`, `Simulation._od_pairs`, `VehicleGenerator`.
⚠️ Every call under this decision is now Kerem's: the readable names since D-2026-09-20-6, the
any-lane `end` since D-2026-09-20-7, the wrong end lane counted as a missed exit since
D-2026-09-20-8.

## D-2026-09-19-25: YAML configs, package defaults and paper scenarios
**What.** `odca/configs/` ships the published vehicle, driver and controller YAML; a paper keeps
its network, demand and run YAML in `code/configs/`. A string where a config, list or table
belongs names a file (relative, or `odca://` for the package); `_base_` plus keys starts from a
file and overrides at any depth; `model:` picks the member of a config family (lane change).
**Evidence.** Kerem, 2026-09-19: "I want YAML."; "We can have separate config.yaml files in
different places. For example a config folder inside odca"; placement answered "Defaults in
odca, scenarios in paper"; "scenario can override the defaults right?".
**Replaces.** nothing.
**Cited by.** `odca/params.py` (`validate`, `ConfigFamily`), `odca/configs/`.

## D-2026-09-19-24: driver split from vehicle
**What.** `Vehicle` keeps only the physical process common to every vehicle: position label,
cell lock with delayed release, forward and lateral movement, exit, trajectory. The decisions move
to `Driver` in `odca/entity/driver.py`: target speed, direction, lane-change curves (through
`models/`), gap acceptance, and the decision state (`_direction_exposure`, last evaluation time and
position). `HumanDriver` runs its own SimPy process (action interval, wake-ups, random slowdown);
`AutonomousDriver` has no process, the `AutonomousController` calls it every controller_dt.
Both sides hold a reference (`vehicle.driver`, `driver.vehicle`) under one contract: the driver
reads vehicle state and reaches neighbours through cells, and changes the vehicle only through a
small command set; the vehicle calls the driver only to wake it and to read tau (the release stays
in `Vehicle`, the part the paper describes). The class constants become config fields: the
driver's (`_LC_PATIENCE`, `_ESCAPE_SPEED`, `_MIN_REEVAL_RATIO`, `_PROGRESSIVE_SPEED_THRESHOLD`,
`_BLOCKAGE_SCAN_MULT`, `_MIN_CREEP_SPEED`) in the driver configs, `_TRAVERSAL_DT` in `SimConfig`.
`HDV` and `AV` classes go; a vehicle's type is its driver's class.
**Evidence.** Kerem, 2026-09-19: "So each Vehicle will have a controller, HDVs will be controlled
by HumanDriver, AVs will be controlled by AutonomousDriver, which collectively get controlled by
AutonomousController"; "Only common Vehicular movement processes stay in the Vehicle class";
"agree with your two way link and the limits." `vehicle.py` is 894 lines with 40 methods.
**Replaces.** nothing.
**Cited by.** HANDOVER N4 (planned); ARCHITECTURE Boundaries, Core types, invariant 6.
⚠️ Mine, not Kerem's: one `AutonomousController` per run as the default; controllers per road
segment are BACKLOG B5, a model feature (roadside units), not a speed-up, since SimPy runs on one
thread and the work is one decision per AV per tick however it is split.

## D-2026-09-19-23: one config per class, ConfigMixin, schemas in params.py
**What.** Each configurable class declares `Config = <schema>` and takes one `cfg` in `__init__`,
plus the runtime objects it needs (env, RNG streams, cells, its vehicle), never inside the config.
All schemas are plain dataclasses in `odca/params.py`, composed by `SimConfig`. `ConfigMixin`
(also there) gives `from_config` (dict, YAML or dataclass in; omegaconf `structured` + `merge`
validates types and unknown keys; `to_object` out) and `save_config` (the resolved config written
into each run's result). omegaconf is used only at the run boundary: inside the simulation every
config is a frozen dataclass with slots, so no attribute access goes through omegaconf.
**Evidence.** Kerem, 2026-09-19: "You may also want to use omegaconf for class initializations.
Looks like inits have too many arguments"; "Public pattern"; "ConfigMixin could be a class to
inherit"; schema home answered "All in odca/params.py". `Vehicle.__init__` has 24 parameters,
`VehicleGenerator` 17.
**Replaces.** nothing (narrows inherited D-2026-09-19-2: same module, now with the mixin).
**Cited by.** HANDOVER N2 (planned).

## D-2026-09-19-22: lane-change probability per distance (MLC) and per second (DLC)
**What.** The logistic MLC curve gives a probability per 5.2 cells driven, the DLC curve a
probability per second. Each evaluation uses q = 1 - (1 - p)^x, x = cells driven since the last
direction evaluation / 5.2 (MLC) or seconds since it (DLC); p = 1 stays 1, x = 0 gives 0. The 10 s
DLC cooldown stays as a refractory period. `odca/models/lane_changing/rate.py`.
**Evidence.** Kerem, 2026-09-19: "MLC per distance, DLC per second (Recommended)". Analysis: with
p per evaluation, 50% of vehicles have attempted the MLC at remaining-distance ratio 0.85 for AVs
(10 Hz) against 0.60 for free-flow HDVs; per second, congested HDVs still reach 0.78; per distance
all cases give 0.60 (docs/lane-change-rate.md). Quick golden re-recorded: all 24 runs moved.
**Replaces.** nothing (the per-evaluation reading was never decided).
**Cited by.** `odca/models/lane_changing/rate.py`, `Vehicle._direction_exposure`, `mandatory.MLC_REFERENCE_CELLS`.

## D-2026-09-19-20: measurement fixes
**What.** `Simulation` runs on `CountingEnvironment`, and `counters["simpy_events"]` is the number of SimPy events processed: the paper's "events" (tex:1172, seize, release, driver and wait events), where the old scalability "total events" summed four behaviour counters. `counters["speed_evaluations"]` counts every speed evaluation (free flow included) next to `cf_evaluations`. `avg_lc_per_km` divides by the distance actually driven (first to last recorded cell). `passage_time_flow` uses the harmonic mean of spot speeds (space-mean speed), so k = q / v holds.
**Evidence.** Opus principal-engineer review 2026-09-19 (`docs/code-review-2026-09-19.md`); Kerem, 2026-09-19: "Fix every bug." Golden S1 seed 1 (300 s): 2,253,912 SimPy events against about 57,000 under the old counter sum; the paper's event figures (tex:1157, tex:1183 table, tex:1197) are restated at paper N11.
**Replaces.** Nothing.
**Cited by.** `odca/simulation/engine.py` `CountingEnvironment`, `_collect_results`; `odca/analysis/metrics.py` `summary_statistics`, `passage_time_flow`.

## D-2026-09-19-19: AV timing and the initial vehicles
**What.** `AVController.register` sets the AV's `action_interval` to `controller_dt`: an AV decides at the controller rate (tex:398), so a blocked AV retries its move every 0.1 s instead of 0.5 s. `Simulation.seed_vehicles` draws each initial vehicle's type from the AV share, with its own RNG stream spawned last.
**Evidence.** Opus principal-engineer review 2026-09-19 (`docs/code-review-2026-09-19.md`); Kerem, 2026-09-19: "Fix every bug." (A19, A20). Before: an AV at standstill lagged up to 0.5 s behind a 10 Hz controller; BN_70av started from an all-HDV road.
**Replaces.** Nothing.
**Cited by.** `odca/entity/controller.py` `register` (the file was `av_controller.py` until
D-2026-09-19-30); `odca/simulation/engine.py` `seed_vehicles`.

## D-2026-09-19-18: lane-change counting and cooldown
**What.** `count_lane_changes` and `last_lc_time` change when a lateral move is granted, not when it is attempted (a patience expiry no longer counts or starts a cooldown). The cooldown gates discretionary lane changes only; mandatory ones (exit lane, blockage) are never delayed by it.
**Evidence.** Opus principal-engineer review 2026-09-19 (`docs/code-review-2026-09-19.md`); Kerem, 2026-09-19: "Fix every bug." (A5, A6); manuscript tex:352 places the cooldown in the DLC description.
**Replaces.** Nothing.
**Cited by.** `odca/entity/vehicle.py` `_advance_to`, `_evaluate_direction`.

## D-2026-09-19-17: exits and the lateral-request race
**What.** The movement loop is the only exit path (the end of the road exits there, no second process). A vehicle that passes its off-ramp without reaching lane 1 takes the next off-ramp downstream, or the segment end from any lane, and `counters["missed_exits"]` counts it; its remaining-distance ratio restarts from where it missed. A lateral request granted in the instant its patience expires is released instead of holding the cell forever.
**Evidence.** Opus principal-engineer review 2026-09-19 (`docs/code-review-2026-09-19.md`); Kerem, 2026-09-19: "Fix every bug." (A7, A8, A10). Before: a missed vehicle exited at the first later cell where it reached lane 1, ramp or not, uncounted. Golden: 6 to 8 missed exits per quick S run.
**Replaces.** Nothing.
**Cited by.** `odca/entity/vehicle.py` `_movement_process`, `_retarget_missed_exit`, `_advance_to`.

## D-2026-09-19-15: per-cell delay
**What.** `metrics.delay` sums, over consecutive trajectory arrivals, max(0, T_arr(c+1) - T_arr(c) - 1/v_max) (cells, s). It replaces total travel time minus distance over v_max, which also counted extra cells driven past a missed off-ramp as delay.
**Evidence.** Manuscript tex:975 defines this formula; Kerem, 2026-09-19: paper is the spec. Found by the session (not in the review). Golden: delay moves on 24/24 runs, S1 seed 1 26.9 to 25.6 s.
**Replaces.** Nothing.
**Cited by.** `odca/analysis/metrics.py` `delay`.

## D-2026-09-19-14: measurement window by exit time
**What.** `summary_statistics` counts every vehicle whose exit time lies in [warmup, sim_duration]; travel time, delay and lane-change rate average over the same vehicles. It replaces "entered after warm-up", which dropped vehicles already on the road at warm-up and understated throughput.
**Evidence.** Manuscript tex:973 ("total vehicles exiting the network during the measurement period"); Kerem: paper is the spec. Opus principal-engineer review 2026-09-19 (`docs/code-review-2026-09-19.md`), checked by the session against the code and the manuscript. Golden (quick, 300 s): throughput up 25 to 35%, e.g. S1 seed 1 2,440 to 3,240 veh/h; smaller in full-length runs.
**Replaces.** Nothing.
**Cited by.** `odca/analysis/metrics.py` `summary_statistics`.

## D-2026-09-19-13: target cell occupancy in the lane-change safety check
**What.** `_check_lc_safety` fails when the target cell has a position label or a lock holder; `find_leader` and `find_follower` start one cell away and never saw it.
**Evidence.** Opus principal-engineer review 2026-09-19 (`docs/code-review-2026-09-19.md`), checked by the session against the code and the manuscript. Kerem: fix bugs first. Golden: S1 seed 1 lane changes per km 3.57 to 2.08.
**Replaces.** Nothing.
**Cited by.** `odca/entity/vehicle.py` `_check_lc_safety`.

## D-2026-09-19-12: one place for position changes
**What.** `self.cell` and `cell.vehicle` are both the vehicle's position and change together in `Vehicle._on_cell_change(new_cell)`: at arrival in a cell (T_arr), at the origin, and on leaving the network (None). The resource lock is separate and is still released tau after the next cell is acquired (T_rel = T_acq + tau). This removes the window in which a slow vehicle was in no cell (lock released, label cleared, not yet arrived) and the one in which a fast vehicle was labelled in two cells.
**Evidence.** Opus principal-engineer review 2026-09-19 (`docs/code-review-2026-09-19.md`), checked by the session against the code and the manuscript. Kerem, 2026-09-19: "Do you think it is a good idea to handle cell's vehicle labels and vehicle's cell labels with callbacks? They change at the same time right?", "like on_cell_change?". Timestamps as the manuscript defines them (tex:232-255): position at T_arr. No timeout(0) needed: SimPy runs a process's code up to its next yield before any woken requester runs.
**Replaces.** Nothing.
**Cited by.** `odca/entity/vehicle.py` `_on_cell_change`, `_delayed_release`, `start`, `_advance_to`, `_exit`.

## D-2026-09-19-11: segment-end vehicles exit from their current lane
**What.** A vehicle bound for the segment end has `destination_lane = None` and leaves from any lane; off-ramp traffic still needs lane 1. Applies to generated and initially placed vehicles. It replaces "return to the entry lane", which made through traffic change lanes back and, in the bottleneck, sent a third of the demand toward the closed lane.
**Evidence.** Manuscript tex:874 ("segment-end vehicles exit from their current lane"); Kerem: paper is the spec. Opus principal-engineer review 2026-09-19 (`docs/code-review-2026-09-19.md`), checked by the session against the code and the manuscript. Golden: S1 seed 1 lane changes per km 4.12 to 3.62.
**Replaces.** Nothing.
**Cited by.** `odca/simulation/generator.py` `_sample_destination`, `odca/simulation/engine.py` `seed_vehicles`, `odca/entity/vehicle.py`.

## D-2026-09-19-10: MIT license
**What.** The package is MIT licensed (`LICENSE`, `pyproject.toml`).
**Evidence.** Inherited from paper-odca-des `DECISIONS.md` D-2026-09-19-10 (Kerem, 2026-09-19, `/architect`).
**Replaces.** Nothing.
**Cited by.** `LICENSE`, `pyproject.toml`.

## D-2026-09-19-9: package scope
**What.** This package holds the simulator core, `odca/params.py`, `analysis` with the one 95% interval
function, the NaSch baseline, the viewers as the `[viewer]` extra, and `odca.experiment`. Papers keep
parameter values, scenario definitions, figures and diagnostics.
**Evidence.** Inherited from paper-odca-des `DECISIONS.md` D-2026-09-19-9 (Kerem, 2026-09-19, `/architect`).
**Replaces.** Nothing.
**Cited by.** `ARCHITECTURE.md` Boundaries; HANDOVER N6, N7.

## D-2026-09-19-8: editable dependency, goldens as tests
**What.** Papers declare `odca-des = { path = "../../odca-des", editable = true }`. Each paper's golden
lives in `tests/golden/<paper>/` and `tests/test_golden.py` must pass before a change merges.
**Evidence.** Inherited from paper-odca-des `DECISIONS.md` D-2026-09-19-8 (Kerem, 2026-09-19, `/architect`).
**Replaces.** Nothing.
**Cited by.** `tests/test_golden.py`, `tests/golden/paper_odca_des/scenarios.py`.

## D-2026-09-19-2: parameter types live in odca
**What.** `VehicleParams`, `ODFlow`, `NetworkConfig`, `SimConfig`, `CELL_LENGTH_M` move to
`odca/params.py`; nothing in `odca` imports a paper's `config`.
**Evidence.** Inherited from paper-odca-des `DECISIONS.md` D-2026-09-19-2 (Kerem, 2026-09-19, `/architect`).
**Replaces.** Nothing.
**Cited by.** HANDOVER N2 (not built yet).

## D-2026-09-19-1: project initialised under this doc set
**What.** odca-des starts as a byte-identical move of paper-odca-des `code/odca/` (git history kept with git filter-repo), with the common doc set plus the `generic` additions.
**Evidence.** Kerem's decisions in paper-odca-des `DECISIONS.md`, D-2026-09-19-6 (one central package), -7 (this repo), -8 (editable dependency, goldens as tests), -9 (scope), -10 (MIT). Proof of the move: paper-odca-des golden 24/24 exact from both sides, 2026-09-19.
**Replaces.** Nothing.
**Cited by.** `HANDOVER.md` (the Type stamp).

## D-2026-03-14-1: one RNG stream per source (inherited)
**What.** Every source of randomness (slowdowns, MLC, DLC, the three driver traits, each
generator) has one `SeedSequence` stream shared by all vehicles; a new stream is spawned last.
**Evidence.** paper-odca-des D-2026-03-14-1 (Kerem, STATUS 2026-03-14).
**Replaces.** nothing.
**Cited by.** `odca/rng.py`, `odca/entity/driver.py` (`TraitSampler`).

