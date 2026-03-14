from typing import Optional

import pycountry
import requests


# get daily weather forecast
def get_weather_forecast(lat: str, lon: str):
    url = "https://api.open-meteo.com/v1/forecast"
    params = {
        "latitude": lat,
        "longitude": lon,
        "daily": "temperature_2m_max,temperature_2m_min,rain_sum",
        "forecast_days": 2,
        "timezone": "auto",
        "models": "ecmwf_ifs" # todo: change model according to different place
    }
    try:
        response = requests.get(url, params=params)
        response.raise_for_status()
        forecast = response.json()
        return forecast["daily"]
    except requests.RequestException as e:
        print(f"error: {e}")
        return None

# get a city's latitude and longitude
def get_location_geo(country: str, city: str) -> Optional[tuple[float, float]]:
    url = "https://geocoding-api.open-meteo.com/v1/search"
    params = {
        "name": city,
        "language": "en",
        "format": "json"
    }
    
    # get country code(alpha_2) through pycountry, pass it to country_code as params
    try:
        params["countryCode"] = pycountry.countries.lookup(country).alpha_2
    except LookupError:
        print(f"error: can't find country code for {country}")

    try:
        response = requests.get(url, params=params)
        response.raise_for_status()
        geo = response.json()
        if "results" in geo and len(geo["results"]) > 0:
            data = geo["results"][0]
            return data["latitude"], data["longitude"]
        print("no result is found in geocoding")
        return None
    except requests.RequestException as e:
        print(f"error: {e}")
        return None