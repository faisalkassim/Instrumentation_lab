# Lab 4: Flask Web Server and MQTT Data Subscription

A Flask server that subscribes to the topic Lab 3's firmware publishes to,
and returns the most recent reading as JSON over HTTP.

## Run

```
pip install flask paho-mqtt
python mqtt_server.py
```

Visit `http://localhost:5000` — refresh to see the latest reading.

## How on_message() works

Invoked automatically whenever a new message arrives on the subscribed
topic. Decodes the payload, parses it as JSON, and overwrites the global
`sensor_data` dict, which the `/` route returns on the next request.
Malformed JSON is caught and logged rather than crashing the server.
