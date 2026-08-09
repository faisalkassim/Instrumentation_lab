# Lab 6: Final Mini Project — Full System Integration with Local Dashboard

Integrates every prior lab into one complete system: the Lab 3 multi-sensor
firmware unchanged, and the Lab 5 dashboard extended with styling, a
timestamp log, and moving-average smoothing on the Light and Distance
graphs.

## Run

Flash `src/main.cpp` to the ESP32, start Mosquitto, then:

```
pip install dash plotly flask paho-mqtt
python realtime_dashboard.py
```

Visit `http://127.0.0.1:8050/`.
