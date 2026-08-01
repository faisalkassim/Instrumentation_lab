# ESP32 MQTT IoT Sensor Project

An ESP32 collects sensor data, publishes it over MQTT to a locally hosted
Mosquitto broker, and Python clients (Flask, then a live Plotly Dash
dashboard) subscribe to and visualize the data in real time.

## Repository structure

| Folder | Lab | What it adds |
|---|---|---|
| `lab2-mqtt-basics/` | Lab 2 | ESP32 + DHT11, first MQTT publish to a local Mosquitto broker |
| `lab3-multi-sensor/` | Lab 3 | Adds LDR + HC-SR04, combines all readings into one JSON payload |
| `lab4-flask-subscriber/` | Lab 4 | Python Flask server subscribing to the MQTT topic |
| `lab5-dash-dashboard/` | Lab 5 | Real-time Plotly Dash web dashboard |
| `lab6-final-integration/` | Lab 6 | Full system integration: styled dashboard, timestamp log, data smoothing |
| `docs/` | — | Combined LaTeX lab reports (Labs 2-4, Labs 5-6) |

## Hardware

- ESP32 DevKit
- DHT11 (temperature/humidity) → GPIO4
- LDR (light) → GPIO34, via a 10kΩ voltage divider
- HC-SR04 (ultrasonic distance) → TRIG GPIO5, ECHO GPIO18 via a 1kΩ/2kΩ voltage divider

## Software stack

- PlatformIO (Arduino framework) for the ESP32 firmware
- Mosquitto as the local MQTT broker
- Python: `paho-mqtt`, `flask`, `dash`, `plotly`

## Setup

1. Run Mosquitto locally: `mosquitto -c mosquitto.conf -v`.
2. Install Python dependencies: `pip install flask paho-mqtt dash plotly`.
3. Flash the firmware for the lab you're working on, then run the matching Python script.
