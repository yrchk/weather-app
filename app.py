# ── IMPORTS ───────────────────────────────────────────────
# flask = our web framework (runs the website)
# requests = lets Python fetch data from the internet
from flask import Flask, render_template, request
import requests

# ── SETTINGS ──────────────────────────────────────────────
app = Flask(__name__)

API_KEY  = "fcda9909706288afb135ef8c4616e5a8"
BASE_URL = "https://api.openweathermap.org/data/2.5/weather"

# ── PYTHON LESSON: Dictionary of weather icons ────────────
# A dictionary stores key:value pairs — like a lookup table
WEATHER_ICONS = {
    "Clear"        : "☀️",
    "Clouds"       : "☁️",
    "Rain"         : "🌧️",
    "Drizzle"      : "🌦️",
    "Thunderstorm" : "⛈️",
    "Snow"         : "❄️",
    "Mist"         : "🌫️",
    "Fog"          : "🌫️",
}

# ── PYTHON LESSON: A helper function ──────────────────────
# This function takes a city name and returns weather data
# It either returns the data dict, or an error message string
def get_weather(city):
    # Build the URL with parameters
    params = {
        "q"     : city,
        "appid" : API_KEY,
        "units" : "metric",   # celsius — change to "imperial" for fahrenheit
    }

    # PYTHON LESSON: try/except — handle errors gracefully
    try:
        # Make the API request
        response = requests.get(BASE_URL, params=params)
        data     = response.json()  # convert response to a dictionary

        # PYTHON LESSON: check the status code
        # 200 = success, 404 = city not found
        if response.status_code == 200:
            # PYTHON LESSON: Extract values from a nested dictionary
            weather_main = data["weather"][0]["main"]

            # PYTHON LESSON: .get() safely gets a value, with a default fallback
            icon = WEATHER_ICONS.get(weather_main, "🌡️")

            # Build and return our own clean dictionary
            return {
                "city"        : data["name"],
                "country"     : data["sys"]["country"],
                "temp"        : round(data["main"]["temp"]),
                "feels_like"  : round(data["main"]["feels_like"]),
                "humidity"    : data["main"]["humidity"],
                "wind"        : round(data["wind"]["speed"]),
                "description" : data["weather"][0]["description"].title(),
                "icon"        : icon,
                "error"       : None
            }
        else:
            return {"error": f"City '{city}' not found. Please try again."}

    except Exception as e:
        return {"error": f"Something went wrong: {str(e)}"}

# ── ROUTES ────────────────────────────────────────────────
@app.route("/", methods=["GET", "POST"])
def index():
    weather = None
    city    = ""

    # PYTHON LESSON: POST means the user submitted the search form
    if request.method == "POST":
        city    = request.form["city"].strip()
        weather = get_weather(city)

    return render_template("index.html", weather=weather, city=city)

# ── RUN ───────────────────────────────────────────────────
if __name__ == "__main__":
    app.run(debug=True)