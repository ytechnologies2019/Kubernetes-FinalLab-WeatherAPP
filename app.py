from flask import Flask, render_template, request
import requests

app = Flask(__name__)


# Convert weather code to a readable description
def weather_description(code):
    descriptions = {
        0: "Clear sky",
        1: "Mainly clear",
        2: "Partly cloudy",
        3: "Overcast",
        45: "Fog",
        48: "Depositing rime fog",
        51: "Light drizzle",
        53: "Moderate drizzle",
        55: "Dense drizzle",
        61: "Slight rain",
        63: "Moderate rain",
        65: "Heavy rain",
        71: "Slight snow",
        73: "Moderate snow",
        75: "Heavy snow",
        80: "Slight rain showers",
        81: "Moderate rain showers",
        82: "Violent rain showers",
        95: "Thunderstorm",
        96: "Thunderstorm with slight hail",
        99: "Thunderstorm with heavy hail"
    }

    return descriptions.get(code, "Unknown")


@app.route("/", methods=["GET", "POST"])
def index():

    weather = None
    error = None
    city = ""

    if request.method == "POST":

        city = request.form.get("city", "").strip()

        if not city:
            error = "Please enter a city."
            return render_template(
                "index.html",
                weather=weather,
                error=error,
                city=city
            )

        try:
            # --------------------------------
            # STEP 1: Find city's coordinates
            # --------------------------------

            geocoding_url = "https://geocoding-api.open-meteo.com/v1/search"

            geocoding_params = {
                "name": city,
                "count": 1,
                "language": "en",
                "format": "json"
            }

            geo_response = requests.get(
                geocoding_url,
                params=geocoding_params,
                timeout=10
            )

            geo_response.raise_for_status()

            geo_data = geo_response.json()

            if "results" not in geo_data:
                error = f"Could not find {city}."

                return render_template(
                    "index.html",
                    weather=weather,
                    error=error,
                    city=city
                )

            location = geo_data["results"][0]

            latitude = location["latitude"]
            longitude = location["longitude"]

            # --------------------------------
            # STEP 2: Get weather
            # --------------------------------

            weather_url = "https://api.open-meteo.com/v1/forecast"

            weather_params = {
                "latitude": latitude,
                "longitude": longitude,

                "current": ",".join([
                    "temperature_2m",
                    "relative_humidity_2m",
                    "apparent_temperature",
                    "wind_speed_10m",
                    "weather_code"
                ]),

                "daily": ",".join([
                    "weather_code",
                    "temperature_2m_max",
                    "temperature_2m_min",
                    "precipitation_sum"
                ]),

                "timezone": "auto"
            }

            weather_response = requests.get(
                weather_url,
                params=weather_params,
                timeout=10
            )

            weather_response.raise_for_status()

            data = weather_response.json()

            # --------------------------------
            # STEP 3: Prepare data for HTML
            # --------------------------------

            current = data["current"]
            daily = data["daily"]

            forecast = []

            for i in range(len(daily["time"])):

                forecast.append({
                    "date": daily["time"][i],
                    "weather": weather_description(
                        daily["weather_code"][i]
                    ),
                    "max_temp": daily["temperature_2m_max"][i],
                    "min_temp": daily["temperature_2m_min"][i],
                    "rain": daily["precipitation_sum"][i]
                })

            weather = {
                "city": location["name"],
                "country": location.get("country", ""),

                "temperature": current["temperature_2m"],
                "humidity": current["relative_humidity_2m"],
                "feels_like": current["apparent_temperature"],
                "wind": current["wind_speed_10m"],

                "description": weather_description(
                    current["weather_code"]
                ),

                "forecast": forecast
            }

        except requests.RequestException:
            error = "Could not connect to the weather API."

        except Exception as e:
            error = f"Something went wrong: {e}"

    return render_template(
        "index.html",
        weather=weather,
        error=error,
        city=city
    )


if __name__ == "__main__":
    app.run(debug=True)
