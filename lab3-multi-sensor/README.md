# Lab 3: Real-Time Data Collection and Transmission Using MQTT

Extends Lab 2 with two more sensors and combines all four readings into a
single JSON payload published on one topic every 5 seconds.

## Wiring

| Sensor | Signal | ESP32 Pin |
|---|---|---|
| DHT11 | Data | GPIO4 |
| LDR | Analog (10kΩ divider) | GPIO34 |
| HC-SR04 | Trigger | GPIO5 |
| HC-SR04 | Echo (1kΩ/2kΩ divider) | GPIO18 |

## Topic published

`esp32/21145124/data`

```json
{"temperature": 27.6, "humidity": 72, "Light": 1755, "distance": 24}
```

## Known issue

If `distance` reads consistently `0`, `pulseIn()` is timing out — check the
ECHO divider wiring and the HC-SR04's 5V supply.
