from flask import Flask, request, jsonify, render_template
import requests

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/weather")
def weather():
    city = request.args.get("city")
    if not city:
        return jsonify({"error": "City is required"}), 400

    geo_url = f"https://geocoding-api.open-meteo.com/v1/search?name={city}&count=1"
    geo_res = requests.get(geo_url).json()

    if "results" not in geo_res or len(geo_res["results"]) == 0:
        return jsonify({"error": "City not found"}), 404

    lat = geo_res["results"][0]["latitude"]
    lon = geo_res["results"][0]["longitude"]

    weather_url = f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&current=temperature_2m,wind_speed_10m"
    weather_res = requests.get(weather_url).json()

    return jsonify({
        "city": city,
        "temperature": weather_res["current"]["temperature_2m"],
        "wind_speed": weather_res["current"]["wind_speed_10m"]
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
