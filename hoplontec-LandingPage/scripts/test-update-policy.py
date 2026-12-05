"""Validate the public update-policy contract before GitHub Pages publication."""
import json
import re
from pathlib import Path

path = Path(__file__).resolve().parent.parent / "nivilog-updates.json"
assert path.stat().st_size <= 32768
policy = json.loads(path.read_text())
assert type(policy["schemaVersion"]) is int and policy["schemaVersion"] == 1
for platform in ("ios", "android"):
    value = policy[platform]
    assert type(value["enabled"]) is bool
    versions = []
    for key in ("minimum", "latest"):
        item = value[key]
        assert re.fullmatch(r"\d{1,6}\.\d{1,6}\.\d{1,6}", item["version"])
        assert type(item["build"]) is int and 1 <= item["build"] <= 2100000000
        versions.append((*map(int, item["version"].split(".")), item["build"]))
    assert versions[0] <= versions[1], "Minimum must not exceed latest"
print("NiviLog update policy is valid; store availability must be verified before activation.")
