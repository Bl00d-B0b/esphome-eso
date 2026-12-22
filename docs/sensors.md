# Entities

Every entity in the packages, with its `dsmr` key (also its `id`), OBIS code
and the packages that include it. Generated from `packages/*.yaml`.

Decimals: digits after the decimal point, as in the telegram (ESO's example
telegrams). Power factors are sent as a ratio with 3 decimals (`0.996`); Home
Assistant shows them in %, where 1 decimal holds the same digits (`99.6`).

Columns: S = Standard, A = Advanced, M = Maximum; 1 / 3 = phases.

## Sensors

| Key / id | Name | OBIS | Unit | Decimals | S1 | S3 | A1 | A3 | M1 | M3 |
|---|---|---|---|---|---|---|---|---|---|---|
| `energy_delivered_lux` | Energy Delivered Total | 1-0:1.8.0 | kWh | 3 | x | x | x | x | x | x |
| `energy_delivered_tariff1` | Energy Delivered T#1 | 1-0:1.8.1 | kWh | 3 | x | x | x | x | x | x |
| `energy_delivered_tariff2` | Energy Delivered T#2 | 1-0:1.8.2 | kWh | 3 | x | x | x | x | x | x |
| `energy_delivered_tariff3` | Energy Delivered T#3 | 1-0:1.8.3 | kWh | 3 | x | x | x | x | x | x |
| `energy_delivered_tariff4` | Energy Delivered T#4 | 1-0:1.8.4 | kWh | 3 | x | x | x | x | x | x |
| `energy_returned_lux` | Energy Returned Total | 1-0:2.8.0 | kWh | 3 | x | x | x | x | x | x |
| `power_delivered` | Power Delivered | 1-0:1.7.0 | kW | 3 | x | x | x | x |  |  |
| `power_delivered_l1` | Power Delivered L1 | 1-0:21.7.0 | kW | 3 | x | x | x | x | x | x |
| `voltage_l1` | Voltage L1 | 1-0:32.7.0 | V | 1 | x | x | x | x | x | x |
| `current_l1` | Current L1 | 1-0:31.7.0 | A | 0 | x | x | x | x | x | x |
| `electricity_failures` | Electricity Failures | 0-0:96.7.21 |  | 0 | x | x | x | x | x | x |
| `electricity_sags_l1` | Electricity Sags L1 | 1-0:32.32.0 |  | 0 | x | x | x | x | x | x |
| `electricity_swells_l1` | Electricity Swells L1 | 1-0:32.36.0 |  | 0 | x | x | x | x | x | x |
| `power_delivered_l2` | Power Delivered L2 | 1-0:41.7.0 | kW | 3 |  | x |  | x |  | x |
| `power_delivered_l3` | Power Delivered L3 | 1-0:61.7.0 | kW | 3 |  | x |  | x |  | x |
| `voltage_l2` | Voltage L2 | 1-0:52.7.0 | V | 1 |  | x |  | x |  | x |
| `current_l2` | Current L2 | 1-0:51.7.0 | A | 0 |  | x |  | x |  | x |
| `voltage_l3` | Voltage L3 | 1-0:72.7.0 | V | 1 |  | x |  | x |  | x |
| `current_l3` | Current L3 | 1-0:71.7.0 | A | 0 |  | x |  | x |  | x |
| `electricity_sags_l2` | Electricity Sags L2 | 1-0:52.32.0 |  | 0 |  | x |  | x |  | x |
| `electricity_sags_l3` | Electricity Sags L3 | 1-0:72.32.0 |  | 0 |  | x |  | x |  | x |
| `electricity_swells_l2` | Electricity Swells L2 | 1-0:52.36.0 |  | 0 |  | x |  | x |  | x |
| `electricity_swells_l3` | Electricity Swells L3 | 1-0:72.36.0 |  | 0 |  | x |  | x |  | x |
| `total_imported_energy` | Reactive Energy Imported Total | 1-0:3.8.0 | kvarh | 3 |  |  | x | x | x | x |
| `total_exported_energy` | Reactive Energy Exported Total | 1-0:4.8.0 | kvarh | 3 |  |  | x | x | x | x |
| `power_returned` | Power Returned | 1-0:2.7.0 | kW | 3 |  |  | x | x |  |  |
| `reactive_power_delivered` | Reactive Power Delivered | 1-0:3.7.0 | kvar | 3 |  |  | x | x |  |  |
| `reactive_power_returned` | Reactive Power Returned | 1-0:4.7.0 | kvar | 3 |  |  | x | x |  |  |
| `power_returned_l1` | Power Returned L1 | 1-0:22.7.0 | kW | 3 |  |  | x | x | x | x |
| `reactive_power_delivered_l1` | Reactive Power Delivered L1 | 1-0:23.7.0 | kvar | 3 |  |  | x | x | x | x |
| `reactive_power_returned_l1` | Reactive Power Returned L1 | 1-0:24.7.0 | kvar | 3 |  |  | x | x | x | x |
| `frequency` | Frequency | 1-0:14.7.0 | Hz | 1 |  |  | x | x | x | x |
| `power_factor` | Power Factor | 1-0:13.7.0 | % | 1 |  |  | x | x | x | x |
| `power_factor_l1` | Power Factor L1 | 1-0:33.7.0 | % | 1 |  |  | x | x | x | x |
| `power_returned_l2` | Power Returned L2 | 1-0:42.7.0 | kW | 3 |  |  |  | x |  | x |
| `power_returned_l3` | Power Returned L3 | 1-0:62.7.0 | kW | 3 |  |  |  | x |  | x |
| `reactive_power_delivered_l2` | Reactive Power Delivered L2 | 1-0:43.7.0 | kvar | 3 |  |  |  | x |  | x |
| `reactive_power_delivered_l3` | Reactive Power Delivered L3 | 1-0:63.7.0 | kvar | 3 |  |  |  | x |  | x |
| `reactive_power_returned_l2` | Reactive Power Returned L2 | 1-0:44.7.0 | kvar | 3 |  |  |  | x |  | x |
| `reactive_power_returned_l3` | Reactive Power Returned L3 | 1-0:64.7.0 | kvar | 3 |  |  |  | x |  | x |
| `power_factor_l2` | Power Factor L2 | 1-0:53.7.0 | % | 1 |  |  |  | x |  | x |
| `power_factor_l3` | Power Factor L3 | 1-0:73.7.0 | % | 1 |  |  |  | x |  | x |
| `energy_returned_tariff1` | Energy Returned T#1 | 1-0:2.8.1 | kWh | 3 |  |  |  |  |  | x |
| `energy_returned_tariff2` | Energy Returned T#2 | 1-0:2.8.2 | kWh | 3 |  |  |  |  |  | x |
| `energy_returned_tariff3` | Energy Returned T#3 | 1-0:2.8.3 | kWh | 3 |  |  |  |  |  | x |
| `energy_returned_tariff4` | Energy Returned T#4 | 1-0:2.8.4 | kWh | 3 |  |  |  |  |  | x |
| `reactive_energy_delivered_tariff1` | Reactive Energy Imported T#1 | 1-0:3.8.1 | kvarh | 3 |  |  |  |  |  | x |
| `reactive_energy_delivered_tariff2` | Reactive Energy Imported T#2 | 1-0:3.8.2 | kvarh | 3 |  |  |  |  |  | x |
| `reactive_energy_delivered_tariff3` | Reactive Energy Imported T#3 | 1-0:3.8.3 | kvarh | 3 |  |  |  |  |  | x |
| `reactive_energy_delivered_tariff4` | Reactive Energy Imported T#4 | 1-0:3.8.4 | kvarh | 3 |  |  |  |  |  | x |
| `reactive_energy_returned_tariff1` | Reactive Energy Exported T#1 | 1-0:4.8.1 | kvarh | 3 |  |  |  |  |  | x |
| `reactive_energy_returned_tariff2` | Reactive Energy Exported T#2 | 1-0:4.8.2 | kvarh | 3 |  |  |  |  |  | x |
| `reactive_energy_returned_tariff3` | Reactive Energy Exported T#3 | 1-0:4.8.3 | kvarh | 3 |  |  |  |  |  | x |
| `reactive_energy_returned_tariff4` | Reactive Energy Exported T#4 | 1-0:4.8.4 | kvarh | 3 |  |  |  |  |  | x |
| `voltage_avg_l1` | Voltage Avg L1 | 1-0:32.24.0 | V | 1 |  |  |  |  |  | x |
| `voltage_avg_l2` | Voltage Avg L2 | 1-0:52.24.0 | V | 1 |  |  |  |  |  | x |
| `voltage_avg_l3` | Voltage Avg L3 | 1-0:72.24.0 | V | 1 |  |  |  |  |  | x |
| `voltage` | Voltage Average | 1-0:12.7.0 | V | 1 |  |  |  |  |  | x |
| `current` | Current Total | 1-0:11.7.0 | A | 0 |  |  |  |  |  | x |
| `current_n` | Current Neutral | 1-0:91.7.0 | A | 0 |  |  |  |  |  | x |
| `current_sum` | Current Sum | 1-0:90.7.0 | A | 0 |  |  |  |  |  | x |
| `abs_power` | Active Power | 1-0:15.7.0 | kW | 3 |  |  |  |  |  | x |
| `apparent_delivery_power` | Apparent Power Delivered | 1-0:9.7.0 | kVA | 3 |  |  |  |  |  | x |
| `apparent_delivery_power_l1` | Apparent Power Delivered L1 | 1-0:29.7.0 | kVA | 3 |  |  |  |  |  | x |
| `apparent_delivery_power_l2` | Apparent Power Delivered L2 | 1-0:49.7.0 | kVA | 3 |  |  |  |  |  | x |
| `apparent_delivery_power_l3` | Apparent Power Delivered L3 | 1-0:69.7.0 | kVA | 3 |  |  |  |  |  | x |
| `apparent_return_power` | Apparent Power Returned | 1-0:10.7.0 | kVA | 3 |  |  |  |  |  | x |
| `apparent_return_power_l1` | Apparent Power Returned L1 | 1-0:30.7.0 | kVA | 3 |  |  |  |  |  | x |
| `apparent_return_power_l2` | Apparent Power Returned L2 | 1-0:50.7.0 | kVA | 3 |  |  |  |  |  | x |
| `apparent_return_power_l3` | Apparent Power Returned L3 | 1-0:70.7.0 | kVA | 3 |  |  |  |  |  | x |
| `active_demand_power` | Active Demand Power | 1-0:1.24.0 | kW | 3 |  |  |  |  |  | x |
| `active_demand_net` | Active Demand Net | 1-0:16.24.0 | kW | 3 |  |  |  |  |  | x |
| `active_demand_abs` | Active Demand Abs | 1-0:15.24.0 | kW | 3 |  |  |  |  |  | x |
| `min_power_factor` | Min Power Factor | 1-0:13.3.0 |  | 3 |  |  |  |  |  | x |
| `period_3_for_instantaneous_values` | Measurement Period | 1-0:0.8.2 | s | 0 |  |  |  |  |  | x |
| `active_energy_import_current_average_demand` | Active Demand Import Avg | 1-0:1.4.0 | kW | 3 |  |  |  |  |  | x |
| `active_energy_export_current_average_demand` | Active Demand Export Avg | 1-0:2.4.0 | kW | 3 |  |  |  |  |  | x |
| `reactive_energy_import_current_average_demand` | Reactive Demand Import Avg | 1-0:3.4.0 | kvar | 3 |  |  |  |  |  | x |
| `reactive_energy_export_current_average_demand` | Reactive Demand Export Avg | 1-0:4.4.0 | kvar | 3 |  |  |  |  |  | x |
| `apparent_energy_import_current_average_demand` | Apparent Demand Import Avg | 1-0:9.4.0 | kVA | 3 |  |  |  |  |  | x |
| `apparent_energy_export_current_average_demand` | Apparent Demand Export Avg | 1-0:10.4.0 | kVA | 3 |  |  |  |  |  | x |
| `voltage_sag_time_l1` | Voltage Sag Duration L1 | 1-0:32.33.0 | s | 0 |  |  |  |  |  | x |
| `voltage_sag_time_l2` | Voltage Sag Duration L2 | 1-0:52.33.0 | s | 0 |  |  |  |  |  | x |
| `voltage_sag_time_l3` | Voltage Sag Duration L3 | 1-0:72.33.0 | s | 0 |  |  |  |  |  | x |
| `voltage_sag_l1` | Voltage Sag L1 | 1-0:32.34.0 | V | 0 |  |  |  |  |  | x |
| `voltage_sag_l2` | Voltage Sag L2 | 1-0:52.34.0 | V | 0 |  |  |  |  |  | x |
| `voltage_sag_l3` | Voltage Sag L3 | 1-0:72.34.0 | V | 0 |  |  |  |  |  | x |
| `voltage_swell_time_l1` | Voltage Swell Duration L1 | 1-0:32.37.0 | s | 0 |  |  |  |  |  | x |
| `voltage_swell_time_l2` | Voltage Swell Duration L2 | 1-0:52.37.0 | s | 0 |  |  |  |  |  | x |
| `voltage_swell_time_l3` | Voltage Swell Duration L3 | 1-0:72.37.0 | s | 0 |  |  |  |  |  | x |
| `voltage_swell_l1` | Voltage Swell L1 | 1-0:32.38.0 | V | 0 |  |  |  |  |  | x |
| `voltage_swell_l2` | Voltage Swell L2 | 1-0:52.38.0 | V | 0 |  |  |  |  |  | x |
| `voltage_swell_l3` | Voltage Swell L3 | 1-0:72.38.0 | V | 0 |  |  |  |  |  | x |

## Text sensors

| Key / id | Name | OBIS | S1 | S3 | A1 | A3 | M1 | M3 |
|---|---|---|---|---|---|---|---|---|
| `timestamp` |  | 0-0:1.0.0 | x | x | x | x | x | x |
| `identification` | DSMR Identification | header | x | x | x | x | x | x |
| `equipment_id` | Equipment Identifier | 0-0:96.1.1 | x | x | x | x | x | x |
| `message_long` | Consumer Message | 0-0:96.13.0 | x | x | x | x | x | x |
| `fw_core_version` | FW Core Version | 1-0:0.2.0 |  |  |  |  |  | x |
| `fw_module_version` | FW Module Version | 1-1:0.2.0 |  |  |  |  |  | x |
| `fw_core_checksum` | FW Core Checksum | 1-0:0.2.8 |  |  |  |  |  | x |
| `fw_module_checksum` | FW Module Checksum | 1-1:0.2.8 |  |  |  |  |  | x |

## Calculated

| Name | Source | All packages |
|---|---|---|
| Meter Last Update | `timestamp` (0-0:1.0.0) as an ISO 8601 timestamp | x |
