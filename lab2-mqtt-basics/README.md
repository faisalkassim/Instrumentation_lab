# Lab 2: Setting Up MQTT with ESP32 and Local Broker

Connects a single DHT11 sensor to the ESP32 and publishes temperature and
humidity as two separate MQTT topics every 5 seconds.

## Topics published

- `esp32/sensors/temperature`
- `esp32/sensors/humidity`

## Verify

```
mosquitto_sub -h localhost -t esp32/sensors/#
```
