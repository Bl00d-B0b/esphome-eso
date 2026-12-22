"""Regenerate docs/sensors.md from packages/*.yaml: python scripts/gen_sensors_md.py"""
import re, sys, pathlib
repo = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ".")
order = ["standard_1f","standard_3f","advanced_1f","advanced_3f","max_1f","max_3f"]
rows = {}  # key -> dict
# Unit and decimals the dsmr component gives a key; accuracy_decimals in a package wins.
DEFAULTS = [(r"electricity_(failures|sags|swells)", "", 0), (r"voltage_(sag|swell)_time|period_3", "s", 0),
            (r"voltage_(sag|swell)", "V", 0), (r"voltage", "V", 3), (r"current", "A", 3), (r"frequency", "Hz", 3),
            (r"min_power_factor", "", 3), (r"power_factor", "%", 3), (r"apparent", "kVA", 3), (r"total_(im|ex)ported_energy|reactive_energy_(delivered|returned)", "kvarh", 3),
            (r"reactive", "kvar", 3), (r"energy_(delivered|returned)", "kWh", 3), (r"", "kW", 3)]
def default(key):
    return next((u, d) for pat, u, d in DEFAULTS if re.match(pat, key))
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
        m = re.match(r"^      accuracy_decimals: (\d+)$", l)
        if m and key: rows[key]["dec"] = int(m[1])
out = ["# Entities", "",
       "Every entity in the packages, with its `dsmr` key (also its `id`), OBIS code",
       "and the packages that include it. Generated from `packages/*.yaml`.", "",
       "Decimals: digits after the decimal point, as in the telegram (ESO's example",
       "telegrams). Power factors are sent as a ratio with 3 decimals (`0.996`); Home",
       "Assistant shows them in %, where 1 decimal holds the same digits (`99.6`).", "",
       "Columns: S = Standard, A = Advanced, M = Maximum; 1 / 3 = phases.", ""]
for sect, title in (("sensor", "Sensors"), ("text_sensor", "Text sensors")):
    num = sect == "sensor"
    out += [f"## {title}", "", "| Key / id | Name | OBIS |" + (" Unit | Decimals |" if num else "") + " S1 | S3 | A1 | A3 | M1 | M3 |",
            "|---|---|---|" + ("---|---|" if num else "") + "---|---|---|---|---|---|"]
    for k, r in rows.items():
        if r["sect"] != sect: continue
        marks = " | ".join("x" if p in r["in"] else "" for p in order)
        extra = ""
        if num:
            unit, dec = default(k)
            extra = f" {unit} | {r.get('dec', dec)} |"
        out.append(f"| `{k}` | {r.get('name','')} | {r['obis'] or ''} |{extra} {marks} |")
    out.append("")
out += ["## Calculated", "", "| Name | Source | All packages |", "|---|---|---|",
        "| Meter Last Update | `timestamp` (0-0:1.0.0) as an ISO 8601 timestamp | x |", ""]
(repo/"docs").mkdir(exist_ok=True)
(repo/"docs/sensors.md").write_text("\n".join(out), encoding="utf-8", newline="\n")
print(len(rows), "keys;", sum(1 for r in rows.values() if not r["obis"]), "without OBIS")
