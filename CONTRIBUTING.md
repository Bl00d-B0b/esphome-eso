# Contributing

Fixes, names, units and docs are welcome.

## Pull requests

1. Fork the repo and branch off `main`.
2. Edit the relevant `packages/*.yaml`:
   - one entry per OBIS object, with the OBIS code and description in the
     comment above it;
   - the key must be an ESPHome `dsmr` key, and `id` equals the key;
   - raw values, no filters.
3. Regenerate `docs/sensors.md` with `python scripts/gen_sensors_md.py` if
   entities change.
4. Open the pull request against `main`. CI validates every package and checks
   that `docs/sensors.md` is current.
