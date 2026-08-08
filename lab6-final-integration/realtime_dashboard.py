import dash
from dash import dcc, html
from dash.dependencies import Input, Output
import plotly.graph_objs as go
import paho.mqtt.client as mqtt
import json
from collections import deque
from datetime import datetime


# Simple moving average, smooths out noise on the Light and Distance readings
def moving_average(data, window=3):
    data = list(data)
    if len(data) < window:
        return data
    return [
        sum(data[max(0, i - window + 1):i + 1]) / len(data[max(0, i - window + 1):i + 1])
        for i in range(len(data))
    ]

# Rolling buffers, last 20 readings per sensor
temperature_data = deque(maxlen=20)
humidity_data = deque(maxlen=20)
light_data = deque(maxlen=20)
distance_data = deque(maxlen=20)
time_data = deque(maxlen=20)


def on_connect(client, userdata, flags, rc):
    print("Connected to MQTT Broker with code: " + str(rc))
    client.subscribe("esp32/21145124/data")


def on_message(client, userdata, msg):
    global temperature_data, humidity_data, light_data, distance_data, time_data
    payload = json.loads(msg.payload.decode())
    temperature_data.append(payload.get("temperature"))
    humidity_data.append(payload.get("humidity"))
    light_data.append(payload.get("Light"))
    distance_data.append(payload.get("distance"))
    now = datetime.now().strftime("%H:%M:%S")
    time_data.append(now)
    print(f"[{now}] Received: {payload}")


mqtt_client = mqtt.Client()
mqtt_client.on_connect = on_connect
mqtt_client.on_message = on_message
mqtt_client.connect("localhost", 1883, 60)
mqtt_client.loop_start()

app = dash.Dash(__name__)
app.title = "Real-Time Sensor Dashboard"

# Shared style for each graph's containing card
CARD_STYLE = {
    'backgroundColor': 'white', 'borderRadius': '10px',
    'padding': '15px', 'boxShadow': '0 2px 8px rgba(0,0,0,0.08)'
}

app.layout = html.Div(style={
    'fontFamily': "'Segoe UI', Arial, sans-serif",
    'backgroundColor': '#eef1f5', 'minHeight': '100vh'
}, children=[
    html.Div(style={'backgroundColor': '#2c3e50', 'padding': '25px 40px', 'color': 'white'}, children=[
        html.H2("ESP32 Real-Time Sensor Dashboard", style={'margin': '0'}),
        html.P("Live temperature, humidity, light, and distance readings",
               style={'margin': '5px 0 0 0', 'color': '#bdc3c7', 'fontSize': '14px'})
    ]),
    dcc.Interval(id='interval-component', interval=5000, n_intervals=0),
    html.Div(style={'display': 'grid', 'gridTemplateColumns': '1fr 1fr',
                     'gap': '20px', 'padding': '30px 40px'}, children=[
        html.Div(style=CARD_STYLE, children=[dcc.Graph(id='temp-graph')]),
        html.Div(style=CARD_STYLE, children=[dcc.Graph(id='humidity-graph')]),
        html.Div(style=CARD_STYLE, children=[dcc.Graph(id='light-graph')]),
        html.Div(style=CARD_STYLE, children=[dcc.Graph(id='distance-graph')]),
    ])
])


# Redraws all four graphs on every interval tick
@app.callback(
    [Output('temp-graph', 'figure'), Output('humidity-graph', 'figure'),
     Output('light-graph', 'figure'), Output('distance-graph', 'figure')],
    [Input('interval-component', 'n_intervals')]
)
def update_graphs(n):
    common_margin = dict(t=40, b=30, l=40, r=20)

    fig1 = go.Figure(data=[go.Scatter(y=list(temperature_data), x=list(time_data),
                                       mode='lines+markers', line=dict(color='#e74c3c'))])
    fig1.update_layout(title='Temperature (°C)', xaxis_title='Time', yaxis_title='°C',
                        plot_bgcolor='#ffffff', paper_bgcolor='white', margin=common_margin)

    fig2 = go.Figure(data=[go.Scatter(y=list(humidity_data), x=list(time_data),
                                       mode='lines+markers', line=dict(color='#3498db'))])
    fig2.update_layout(title='Humidity (%)', xaxis_title='Time', yaxis_title='%',
                        plot_bgcolor='#ffffff', paper_bgcolor='white', margin=common_margin)

    fig3 = go.Figure(data=[go.Scatter(y=moving_average(light_data), x=list(time_data),
                                       mode='lines+markers', line=dict(color='#f39c12'))])
    fig3.update_layout(title='Light Intensity (smoothed)', xaxis_title='Time', yaxis_title='Analog Value',
                        plot_bgcolor='#ffffff', paper_bgcolor='white', margin=common_margin)

    fig4 = go.Figure(data=[go.Scatter(y=moving_average(distance_data), x=list(time_data),
                                       mode='lines+markers', line=dict(color='#2ecc71'))])
    fig4.update_layout(title='Distance (cm, smoothed)', xaxis_title='Time', yaxis_title='cm',
                        plot_bgcolor='#ffffff', paper_bgcolor='white', margin=common_margin)

    return fig1, fig2, fig3, fig4


if __name__ == '__main__':
    app.run(debug=True)
