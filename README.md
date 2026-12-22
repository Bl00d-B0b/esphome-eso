# esphome-eso

ESPHome sensor packages for ESO (Lithuania) smart electricity meters, read over
the P1 port. There is one package per ESO data profile and phase count.

The packages use ESPHome's built-in [`dsmr`](https://esphome.io/components/sensor/dsmr)
component. There is no custom component.

## Requirements

- ESPHome 2026.6.0 or newer. Older releases bundle a DSMR parser that rejects
  ESO's grid frequency format (`1-0:14.7.0(49.5*Hz)`) and drop the whole
  telegram.
- A P1 reader on a UART RX pin, with the P1 request line on a GPIO.

## Packages

| Profile | 1-phase | 3-phase | Entities (1F / 3F) |
|---|---|---|---|
| Standard (Standartinis) | `packages/p1_standard_1f.yaml` | `packages/p1_standard_3f.yaml` | 17 / 27 |
| Advanced (Išplėstinis) | `packages/p1_advanced_1f.yaml` | `packages/p1_advanced_3f.yaml` | 28 / 46 |
| Maximum (Maksimalus) | `packages/p1_max_1f.yaml` | `packages/p1_max_3f.yaml` | 24 / 97 |

CTVT meters use the 3-phase packages. Pick the profile your meter is set to;
the full list of entities is in [`docs/sensors.md`](docs/sensors.md).

Each package holds only `sensor:` and `text_sensor:` entries. The device
config provides `uart:` and the `dsmr:` hub.

Every package also adds **Meter Last Update**, a timestamp text sensor built
from the meter clock (`0-0:1.0.0`). The UTC offset comes from the summer/winter
flag in the telegram (+03:00 / +02:00), so no `time:` source is needed.

## Decimals

The packages set `accuracy_decimals` to the format of each value in the
telegram, taken from ESO's example telegrams, so Home Assistant shows the
digits the meter sends and no more:

| Values | Unit | Decimals |
|---|---|---|
| Energy, reactive energy | kWh, kvarh | 3 |
| Power, reactive and apparent power, demand | kW, kvar, kVA | 3 |
| Voltage | V | 1 |
| Frequency | Hz | 1 |
| Power factor (sent as a ratio, `0.996`; shown in % as `99.6`) | % | 1 |
| Min power factor (sent and shown as a ratio, `0.000`) | - | 3 |
| Current | A | 0 |
| Counters, sag and swell values, measurement period | -, V, s | 0 |

The value per entity is in [`docs/sensors.md`](docs/sensors.md).

## Usage

```yaml
uart:
  rx_pin: D7
  baud_rate: 115200
  rx_buffer_size: 3072

dsmr:
  request_pin: D5
  request_interval: 10s
  max_telegram_length: 3072
  # decryption_key: !secret p1_key   # only for an encrypted P1 feed

packages:
  eso: github://Bl00d-B0b/esphome-eso/packages/p1_max_3f.yaml@main
```

[`example.yaml`](example.yaml) is a complete ESP8266 (D1 mini) device.

## Buffer sizes

Set `max_telegram_length` and `rx_buffer_size` to the same value, large enough
for a whole telegram:

| Profile | Phases | Telegram size | `max_telegram_length` / `rx_buffer_size` |
|---|---|---|---|
| Standard | 1 | 484 B | 768 |
| Standard | 3 | 690 B | 1024 |
| Advanced | 1 | 746 B | 1024 |
| Advanced | 3 | 1136 B | 1536 |
| Maximum | 1 | 644 B | 1024 |
| Maximum | 3 | 2339 B | 3072 |

Sizes are the whole telegram, header to checksum line, with CRLF line endings.
They are counted from the field list of each profile in ESO's data model, using
the line formats of ESO's example telegrams. Every field has a fixed width, so
the size does not change at run time. CTVT meters send the 3-phase telegram.

## Data source

Field and OBIS mapping follow ESO's P1 data model,
[`p1-duomenu-modelis.xlsx`](https://www.eso.lt/web/storage/public/uploads/2025/07/p1-duomenu-modelis.xlsx)
(July 2025).

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md).

## License

MIT, see [LICENSE](LICENSE).
