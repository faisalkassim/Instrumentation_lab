# Lab 5: Web Dashboard for Real-Time Sensor Data Visualization Using Plotly/Dash

Subscribes to the same MQTT topic as Lab 4, feeds incoming readings into
rolling buffers, and redraws four Plotly line charts every 5 seconds via
`dcc.Interval`.

## Run

```
pip install dash plotly flask paho-mqtt
python realtime_dashboard.py
```

Visit `http://127.0.0.1:8050/`.

## Note

Requires Dash 3.0+ syntax (`app.run`, not `app.run_server`).
