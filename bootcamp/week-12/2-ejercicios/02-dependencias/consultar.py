"""Consulta en OSV.dev cada paquete de un uv.lock. Solo envía nombres y versiones públicas."""

import json
import sys
import tomllib
import urllib.request
from pathlib import Path


def advisories(name: str, version: str) -> list[dict]:
    body = json.dumps({"version": version, "package": {"name": name, "ecosystem": "PyPI"}}).encode()
    with urllib.request.urlopen("https://api.osv.dev/v1/query", body, timeout=20) as response:
        return json.load(response).get("vulns", [])


if __name__ == "__main__":
    lock = tomllib.loads(Path(sys.argv[1]).read_text())
    for package in lock["package"]:
        if "registry" not in package["source"]:
            continue  # Tu propio proyecto no está en PyPI.
        found = [item for item in advisories(package["name"], package["version"]) if item["id"].startswith("GHSA")]
        print(f"{package['name']} {package['version']}: {len(found)}")
        for item in found:
            print("   ", next(iter(item.get("aliases", [])), item["id"]), "-", item.get("summary", "")[:80])
