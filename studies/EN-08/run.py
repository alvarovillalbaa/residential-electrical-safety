"""Partial identification of residential fire comparisons, using only aggregate data."""

import argparse
import hashlib
import json
from pathlib import Path

from fractions import Fraction as Q
from itertools import product


def per_ten_thousand(events, exposure):
    if exposure is None:
        return None
    require(exposure > 0 and events >= 0, "positive exposure and nonnegative count required")
    return round(float(10000 * Q(events) / exposure), 6)


def experiment(p):
    data = p["denmark_parking_2017_2025"]
    gap = data["total"] - sum(data[k] for k in ("conventional", "battery_ev", "hybrid"))
    require(gap == 1, "account for unassigned incident")
    require(per_ten_thousand(0, None) is None, "absence of exposure is not zero risk")
    try:
        per_ten_thousand(1, 0)
    except ValueError:
        pass
    else:
        raise ValueError("zero exposure accepted")
    groups = {"battery_ev": data["battery_ev"], "hybrid": data["hybrid"],
              "combined": data["battery_ev"] + data["hybrid"]}
    parking = {}
    for category, count in groups.items():
        conventional = data["conventional"]
        comparisons = {}
        for allocation, a, b in (("unassigned", count, conventional),
                                 ("extra_comparator", count, conventional + gap),
                                 ("extra_exposed", count + gap, conventional)):
            threshold = Q(a, a+b)
            scenarios = []
            for exposure_pct, severity in product(p["denmark_exposure_share_grid_pct"],
                                                  p["severity_multipliers"]):
                share = Q(exposure_pct, 100)
                ratio = Q(a, b) * (1-share) / share
                # Independently assign 10,000 assumed hours to the two classes.
                ratio_check = (a / (100 * exposure_pct)) / (b / (10000 - 100 * exposure_pct))
                require(abs(ratio - ratio_check) < 1e-12 and (ratio > 1) == (share < threshold),
                        "conditional comparison")
                scenarios.append({"assumed_exposure_pct": exposure_pct,
                                  "assumed_severity_ratio": severity,
                                  "rate_ratio": round(float(ratio), 6),
                                  "harm_ratio": round(float(ratio * severity), 6)})
            comparisons[allocation] = {"parity_exposure_pct": round(float(threshold * 100), 6),
                                       "scenarios": scenarios}
        parking[category] = comparisons
    all_vehicles = p["denmark_all_2025"]
    contrast = Q(all_vehicles["electric_hybrid_per_10000"]) / Q(all_vehicles["other_per_10000"])
    require(contrast == Q(1, 4), "published fleet rates")
    german = p["germany_home_storage_2023"]
    rate = {}
    for fraction in p["germany_reporting_fraction"]:
        events = Q(german["annualized_count"]) / Q(fraction)
        rate[fraction] = per_ten_thousand(events, german["average_installed"])
    require(abs(rate["1"] * 4 - rate["1/4"]) < .000003, "reporting sensitivity")
    # Any assignment of residential status to incident types must respect both margins.
    total = data["total"]
    residential = data["residential_affiliation"]
    n = groups["combined"]
    overlap = [max(0, n + residential - total), min(n, residential)]
    require(overlap == [0, 5], "marginal intersection bounds")
    return {"dk_parking_unassigned": gap,
            "dk_parking_electric_or_hybrid_residential_overlap_bounds_known_classes": overlap,
            "dk_parking_events_per_10000_h": per_ten_thousand(n, data["parking_hours"]),
            "dk_parking_sensitivities": parking,
            "dk_all_settings_electric_hybrid_vs_other_frequency_ratio": float(contrast),
            "dk_all_settings_severity_ratio_for_equal_harm": float(1 / contrast),
            "de_home_storage_annualized_per_10000_systems_by_assumed_reporting_fraction": rate,
            "unidentified": {name: None for name in p["exclusions"]},
            "garage_hypothesis": "unidentified"}


HERE = Path(__file__).resolve().parent


def require(condition, detail):
    if not condition:
        raise ValueError(detail)


def digest(name):
    return hashlib.sha256((HERE / name).read_bytes()).hexdigest()


def encode(value):
    return (json.dumps(value, indent=2, sort_keys=True, allow_nan=False) + "\n").encode()


def create(name, data):
    with (HERE / name).open("xb") as stream:
        stream.write(data)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    for action in ("seal", "capture", "verify"):
        mode.add_argument("--" + action, action="store_true")
    args = parser.parse_args()
    protocol = json.loads((HERE / "protocol.json").read_bytes())
    files = ("protocol.json", "run.py", *protocol.get("files", []))
    hashes = {f: digest(f) for f in files}
    if args.seal:
        create("freeze.json", encode(hashes))
        return
    require(encode(hashes) == (HERE / "freeze.json").read_bytes(), "changed study inputs")
    mark = {"study": protocol["study"], "freeze_sha256": digest("freeze.json")}
    if args.capture:
        create("first-attempt.json", encode(mark))
    require((HERE / "first-attempt.json").read_bytes() == encode(mark), "wrong attempt")
    result = encode(mark | experiment(protocol))
    if args.capture:
        create("result.json", result)
    require(result == (HERE / "result.json").read_bytes(), "replay mismatch")
    print(mark["study"], "PASS", digest("result.json"))


if __name__ == "__main__":
    main()
