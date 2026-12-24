"""Conservative, offline normalization of fictional report lines."""

from decimal import Decimal
import json
import re


TESTS = {
    "hgb": ("Hemoglobin", {"g/L": 1, "g/dL": 10}, "g/L"),
    "hba1c": ("HbA1c", {"%": 1}, "%"),
    "glucose fasting": ("Fasting glucose", {"mg/dL": 1}, "mg/dL"),
    "glucose post meal": ("Post-meal glucose", {"mg/dL": 1}, "mg/dL"),
    "ferritin": ("Ferritin", {"ng/mL": 1}, "ng/mL"),
}
ALIASES = {"hemoglobin": "hgb", "haemoglobin": "hgb", "fasting glucose": "glucose fasting"}


def normalize(line):
    result = dict(source=line, status="review")
    match = re.fullmatch(r"(.+?)\s+([<>]?)(\d+(?:\.\d+)?)\s+(\S+)", line.strip())
    if not match:
        return dict(result, reason="Check the value and units")
    name, sign, value, unit = match.groups()
    key = " ".join(name.casefold().split())
    key = ALIASES.get(key, key)
    if key not in TESTS:
        return dict(result, reason="Test or collection context is unclear")
    title, factors, target = TESTS[key]
    if unit not in factors:
        return dict(result, reason="Unit not validated for this test")
    converted = Decimal(value) * factors[unit]
    return dict(result, series=title, value=f"{sign}{converted:f} {target}",
                status="bound" if sign else "numeric")


def experiment():
    rows = ["HGB 142 g/L", "Haemoglobin 14.2 g/dL", "HbA1c 5.4 %",
            "Fasting glucose 92 mg/dL", "Glucose 95 mg/dL",
            "Glucose post meal 112 mg/dL", "Ferritin <5 ng/mL", "HbA1c 5 mg/dL"]
    return [normalize(row) for row in rows]


if __name__ == "__main__":
    print(json.dumps(experiment(), indent=2))
