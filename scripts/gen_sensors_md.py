"""Regenerate docs/sensors.md from packages/*.yaml: python scripts/gen_sensors_md.py"""
import re, sys, pathlib
repo = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ".")
order = ["standard_1f","standard_3f","advanced_1f","advanced_3f","max_1f","max_3f"]
rows = {}  # key -> dict
for p in order:
    sect = None; key = None; obis = None; desc = None
    for l in (repo/f"packages/p1_{p}.yaml").read_text(encoding="utf-8").splitlines():
        if l.startswith("sensor:"): sect = "sensor"
        elif l.startswith("text_sensor:"): sect = "text_sensor"
        m = re.match(r"^    # (\S+) — (.+)$", l)
        if m: obis, desc = m[1], m[2]; continue
        m = re.match(r"^    ([a-z0-9_]+):$", l)
        if m: key = m[1]; r = rows.setdefault(key, {"sect": sect, "obis": obis, "desc": desc, "in": set()}); r["in"].add(p); continue
        m = re.match(r'^      name: "([^"]+)"', l)
        if m and key: rows[key]["name"] = m[1]
out = ["# Entities", "",
       "Every entity in the packages, with its `dsmr` key (also its `id`), OBIS code",
       "and the packages that include it. Generated from `packages/*.yaml`.", "",
       "Columns: S = Standard, A = Advanced, M = Maximum; 1 / 3 = phases.", ""]
for sect, title in (("sensor", "Sensors"), ("text_sensor", "Text sensors")):
    out += [f"## {title}", "", "| Key / id | Name | OBIS | S1 | S3 | A1 | A3 | M1 | M3 |", "|---|---|---|---|---|---|---|---|---|"]
    for k, r in rows.items():
        if r["sect"] != sect: continue
        marks = " | ".join("x" if p in r["in"] else "" for p in order)
        out.append(f"| `{k}` | {r.get('name','')} | {r['obis'] or ''} | {marks} |")
    out.append("")
out += ["## Calculated", "", "| Name | Source | All packages |", "|---|---|---|",
        "| Meter Last Update | `timestamp` (0-0:1.0.0) as an ISO 8601 timestamp | x |", ""]
(repo/"docs").mkdir(exist_ok=True)
(repo/"docs/sensors.md").write_text("\n".join(out), encoding="utf-8", newline="\n")
print(len(rows), "keys;", sum(1 for r in rows.values() if not r["obis"]), "without OBIS")
