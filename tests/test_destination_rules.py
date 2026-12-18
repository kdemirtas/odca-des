"""The two destination rules: no discretionary change away from the exit lane near the exit
(D-2026-10-03-5) and the stop line ahead of an off-ramp (D-2026-10-03-6). Off by default."""

import sys
from dataclasses import replace

import pytest

from odca.entity.vehicle import LaneChangeReason
from odca.params import DriverConfig, LogisticLaneChangeConfig
from odca.simulation.engine import Simulation

sys.path.insert(0, "tests/golden/paper_lc_logistic")
try:
    from config import sim_config
finally:
    sys.path.remove("tests/golden/paper_lc_logistic")
    for name in ("config",):
        sys.modules.pop(name, None)

NUM_CELLS = 800
FORCED = 0.05  # below this remaining ratio the mandatory curve is 1


def _run(keeps: bool, stops: bool, av_penetration: float):
    config = sim_config(sim_duration=600.0, warmup=0.0, seed=42, av_penetration=av_penetration)

    def with_rules(driver):
        return replace(driver, stops_for_offramp=stops,
                       lane_change=replace(driver.lane_change, dlc_keeps_destination=keeps))

    config = replace(config, hdv_driver=with_rules(config.hdv_driver),
                     av_driver=with_rules(config.av_driver))
    return Simulation(config).run().vehicles


def _offramp_vehicles(vehicles):
    return [v for v in vehicles if v.initial_distance is not None and v.time_exited is not None
            and v.origin_cell.idx + v.initial_distance < NUM_CELLS]


def _late_changes_away(vehicles):
    """Discretionary changes out of the exit lane inside the forced zone, by vehicles that
    reached their first destination (their leg is then the whole trip)."""
    found = 0
    for vehicle in vehicles:
        if vehicle.count_missed_exits or vehicle.initial_distance is None:
            continue
        destination = vehicle.origin_cell.idx + vehicle.initial_distance
        for record in vehicle.lane_changes:
            ratio = (destination - record.cell_idx) / vehicle.initial_distance
            if (record.reason is LaneChangeReason.DLC and ratio <= FORCED
                    and abs(record.to_lane - 1) > abs(record.from_lane - 1)
                    and destination < NUM_CELLS):
                found += 1
    return found


def test_both_rules_are_off_unless_a_config_turns_them_on():
    assert DriverConfig.__dataclass_fields__["stops_for_offramp"].default is False
    fields = LogisticLaneChangeConfig.__dataclass_fields__
    assert fields["dlc_keeps_destination"].default is False


def test_stop_line_lets_no_vehicle_pass_its_offramp_and_holds_none_for_good():
    # a mixed fleet, so human drivers (one decision a second) are held and released too
    # with the first rule on in both runs: few vehicles then reach the line, which is how
    # the two rules are meant to be used (the line alone costs delay behind held vehicles)
    without = _run(keeps=True, stops=False, av_penetration=0.5)
    assert sum(v.count_missed_exits > 0 for v in _offramp_vehicles(without)) > 0
    with_line = _run(keeps=True, stops=True, av_penetration=0.5)
    stopped = _offramp_vehicles(with_line)
    assert sum(v.count_missed_exits > 0 for v in stopped) == 0
    # nobody is left waiting at a line: as many off-ramp vehicles got out as without the
    # rule, within 5%, and so did the whole fleet
    assert len(stopped) >= 0.95 * len(_offramp_vehicles(without))
    done = sum(v.time_exited is not None for v in with_line)
    assert done >= 0.95 * sum(v.time_exited is not None for v in without)


def test_weight_is_one_minus_the_mandatory_curve_with_one_more_lane():
    from types import SimpleNamespace

    from odca.entity.driver import HumanDriver
    from odca.models.lane_changing.mandatory import mlc_probability

    def weight(lane, side_lane, destination_lane, ratio):
        vehicle = SimpleNamespace(destination_lane=destination_lane, destination_cell_idx=300,
                                  cell=SimpleNamespace(lane=SimpleNamespace(idx=lane)))
        driver = SimpleNamespace(vehicle=vehicle, _remaining_distance_ratio=lambda: ratio,
                                 lane_change=SimpleNamespace(
                                     mlc_k=8.0, mlc_r0=0.3, dlc_keeps_destination_k=None,
                                     dlc_keeps_destination_r0=None))
        driver._lane_changes_to_destination = lambda: abs(lane - destination_lane)
        side = SimpleNamespace(lane=SimpleNamespace(idx=side_lane))
        return HumanDriver._keeps_destination_weight(driver, side)

    # in the exit lane, the lane beside leaves one change to make
    assert weight(1, 2, 1, 0.5) == pytest.approx(1 - mlc_probability(0.5, 1, 8.0, 0.3))
    # one lane short already, moving further away leaves two
    assert weight(2, 3, 1, 0.5) == pytest.approx(1 - mlc_probability(0.5, 2, 8.0, 0.3))
    assert weight(1, 2, 1, 0.04) == 0.0            # the forced zone rules it out
    assert weight(3, 2, 1, 0.04) == 1.0            # toward the destination: untouched
    assert weight(2, 3, None, 0.04) == 1.0         # no destination lane: untouched


def test_no_discretionary_change_away_from_the_exit_lane_in_the_forced_zone():
    assert _late_changes_away(_run(keeps=True, stops=False, av_penetration=0.0)) == 0


def _weighing_driver(lane_change, weight=None, lane=1, side_lane=2, destination_lane=1,
                     ratio=0.5):
    """A stand-in driver in `lane`, considering `side_lane`, with the package's own rules.

    `weight` replaces the destination weight by a constant; None keeps the real one.
    """
    from types import SimpleNamespace

    from odca.entity.driver import HumanDriver

    vehicle = SimpleNamespace(destination_lane=destination_lane, destination_cell_idx=300,
                              speed=4.0, cell=SimpleNamespace(lane=SimpleNamespace(idx=lane)))
    driver = SimpleNamespace(vehicle=vehicle, lane_change=lane_change,
                             _remaining_distance_ratio=lambda: ratio)
    driver._lane_changes_to_destination = lambda: abs(lane - destination_lane)
    if weight is None:
        driver._keeps_destination_weight = (
            lambda side: HumanDriver._keeps_destination_weight(driver, side))
    else:
        driver._keeps_destination_weight = lambda side: weight
    side = SimpleNamespace(lane=SimpleNamespace(idx=side_lane))
    return driver, side


def test_weighted_dlc_probability_over_one_second_is_the_same_at_any_evaluation_rate():
    """Reviewer 1 of paper-lc-logistic (Transportmetrica B, 2026-12-18): with p = 0.5 and
    w = 0.5 the weighted probability over one second was 25.0% at one evaluation, 27.1% at
    two and 28.9% at ten, because the weight was applied after the rate conversion. Weighed
    first, every split gives w p = 25.0% (D-2026-12-18-1)."""
    from odca.entity.driver import HumanDriver

    lane_change = replace(sim_config().hdv_driver.lane_change, dlc_keeps_destination=True)
    driver, side = _weighing_driver(lane_change, weight=0.5)
    side_speed = driver.vehicle.speed + lane_change.dlc_v0   # dv = v0: the curve gives 0.5
    cumulative = {}
    for evaluations in (1, 2, 10):
        per_evaluation = HumanDriver._dlc_request_probability(
            driver, side, side_speed, 1.0 / evaluations)
        cumulative[evaluations] = 1 - (1 - per_evaluation) ** evaluations
    assert cumulative[1] == pytest.approx(0.25)
    assert cumulative[2] == pytest.approx(0.25)
    assert cumulative[10] == pytest.approx(0.25)
    # the weight is applied before the conversion, so switching it off gives p itself at x = 1
    unweighted = _weighing_driver(replace(lane_change, dlc_keeps_destination=False), weight=0.5)
    assert HumanDriver._dlc_request_probability(*unweighted, side_speed, 1.0) == pytest.approx(0.5)


def test_destination_weight_curve_defaults_to_the_mandatory_one_and_takes_its_own():
    from odca.models.lane_changing.mandatory import mlc_probability

    fields = LogisticLaneChangeConfig.__dataclass_fields__
    assert fields["dlc_keeps_destination_k"].default is None
    assert fields["dlc_keeps_destination_r0"].default is None
    own = replace(sim_config().hdv_driver.lane_change, dlc_keeps_destination=True)
    driver, side = _weighing_driver(own, ratio=0.5)
    assert driver._keeps_destination_weight(side) == pytest.approx(
        1 - mlc_probability(0.5, 1, own.mlc_k, own.mlc_r0))
    separate = replace(own, dlc_keeps_destination_k=4.0, dlc_keeps_destination_r0=0.5)
    driver, side = _weighing_driver(separate, ratio=0.5)
    assert driver._keeps_destination_weight(side) == pytest.approx(
        1 - mlc_probability(0.5, 1, 4.0, 0.5))
    assert driver._keeps_destination_weight(side) != pytest.approx(
        1 - mlc_probability(0.5, 1, own.mlc_k, own.mlc_r0))
    # one of the two set: the other stays the driver's own
    steepness_only = replace(own, dlc_keeps_destination_k=4.0)
    driver, side = _weighing_driver(steepness_only, ratio=0.5)
    assert driver._keeps_destination_weight(side) == pytest.approx(
        1 - mlc_probability(0.5, 1, 4.0, own.mlc_r0))


@pytest.mark.parametrize("field", ["dlc_keeps_destination_k", "dlc_keeps_destination_r0"])
def test_destination_weight_curve_is_validated(field):
    from dataclasses import asdict

    from omegaconf.errors import ValidationError

    from odca.params import HumanDriverConfig, validate

    hdv = sim_config().hdv_driver
    with pytest.raises(ValueError, match=field):
        replace(hdv.lane_change, **{field: 0.0})
    with pytest.raises(ValueError, match=field):
        replace(hdv.lane_change, **{field: -1.0})
    as_mapping = asdict(hdv)
    as_mapping["lane_change"][field] = "steep"
    with pytest.raises(ValidationError):
        validate(HumanDriverConfig, as_mapping)
    as_mapping["lane_change"][field] = 4
    assert getattr(validate(HumanDriverConfig, as_mapping).lane_change, field) == 4.0
