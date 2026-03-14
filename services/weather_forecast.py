import random

import pandas as pd

from utils.open_meteo_utility import get_location_geo, get_weather_forecast


def get_default_forecast(country: str = "Taiwan", city: str = "Taipei"):
  # default使用Taipei, Taiwan的天氣預報
  geo_data = get_location_geo(country, city)

  if geo_data is None:
      return None

  weather_data = get_weather_forecast(*geo_data)
  df = pd.DataFrame(weather_data)
  result = f"{df.loc[1, "time"]}  {city}, {country}\n\n最高溫: {df.loc[1, "temperature_2m_max"]}°C   最低溫: {df.loc[1, "temperature_2m_min"]}°C   降雨量: {df.loc[1, "rain_sum"]}mm"
  return result


def get_random_quotes():
  quotes = [
    "Keep shining, the world needs your light ✨",
    "Small steps today lead to big victories tomorrow 🚀",
    "Believe in yourself—you’re stronger than you think 💪",
    "Every day is a fresh start. Make it count 🌅",
    "Stay positive, work hard, and make it happen 🌟",
    "Your effort today builds your success tomorrow 🏆",
    "Dream big and dare to try 🌈",
    "Progress, not perfection—keep moving forward 🚶‍♂️",
    "You’ve got this. Keep going 🔥",
    "Shine bright and spread good vibes today ✨😊"
  ]
  result = random.choice(quotes)
  return result
   