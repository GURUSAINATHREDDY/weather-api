from flask import Flask, jsonify

app = Flask(__name__)

@app.route('/weather')
def weather():
    data = {
        "city": "Hyderabad",
        "temperature": "29°C",
        "humidity": "62%",
        "condition": "Partly Cloudy",
        "wind_speed": "12 km/h"
    }
    return jsonify(data)

@app.route('/')
def home():
    return jsonify({"message": "Welcome to Sainath's Weather API!"})

if __name__ == '__main__':
    app.run(debug=True)
