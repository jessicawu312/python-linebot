# python-linebot

A LINE bot service built with **FastAPI** that broadcasts tomorrow's weather forecast plus a short motivational quote to all followers, either on a daily schedule or through a manually triggered HTTP endpoint.

## Features

- **Weather forecast**: Fetches the daily max/min temperature and rainfall for a city from the [Open-Meteo](https://open-meteo.com/) API (geocoding + forecast).
- **Motivational quotes**: Appends a random quote to each notification.
- **LINE broadcast**: Sends the message to all followers through the LINE Messaging API.
- **Scheduled notifications**: A background scheduler sends the broadcast every day at 22:00.
- **Manual trigger**: `GET /broadcast` sends the broadcast on demand, which is handy for testing.

## Tech Stack

| Area          | Tools                               |
| ------------- | ----------------------------------- |
| Language      | Python 3.12                         |
| Web framework | FastAPI, Uvicorn                    |
| Messaging     | line-bot-sdk (LINE Messaging API)   |
| Scheduling    | schedule (background thread)        |
| Data / HTTP   | requests, pandas, pycountry         |
| External APIs | Open-Meteo (forecast and geocoding) |

## How It Works

```
          22:00 daily (schedule)          GET /broadcast (manual)
                    \                          /
                     v                        v
              broadcast_weather_job()  (main.py)
                    |
                    |-- get_default_forecast()   services/weather_forecast.py
                    |       |-- get_location_geo()      -> Open-Meteo Geocoding API
                    |       '-- get_weather_forecast()  -> Open-Meteo Forecast API
                    |-- get_random_quotes()
                    '-- LineBotApi.broadcast(...)        -> LINE Messaging API
```

The default location is **Taipei, Taiwan**. The message contains tomorrow's date, max/min temperature and rainfall.

## Project Structure

```
python-linebot/
├── main.py                       # FastAPI app, broadcast job, scheduler, /broadcast endpoint
├── services/
│   └── weather_forecast.py       # Builds the forecast message and picks a random quote
├── utils/
│   ├── dependencies.py           # App lifespan: loads config and creates the LINE clients
│   ├── open_meteo_utility.py     # Open-Meteo geocoding and forecast API wrappers
│   ├── config.example.json       # Config template
│   └── config.json               # Your credentials (NOT committed)
├── requirements.txt
└── README.md
```

## Requirements

- Python 3.12+ (the code uses f-string syntax that is not valid before 3.12)
- A [LINE Messaging API channel](https://developers.line.biz/console/) (channel access token and channel secret)

## Setup

### 1. Install

```bash
python3.12 -m venv linebot_venv
source linebot_venv/bin/activate        # Windows: linebot_venv\Scripts\activate
pip install -r requirements.txt
```

### 2. Configuration

Copy the template and fill in your own credentials:

```bash
cp utils/config.example.json utils/config.json
```

```json
{
  "linebot": {
    "token": "YOUR_CHANNEL_ACCESS_TOKEN",
    "secret": "YOUR_CHANNEL_SECRET"
  }
}
```

- The channel access token and secret are in the LINE Developers Console, under your channel's **Messaging API** tab.
- `utils/config.json` is listed in `.gitignore` so credentials are never pushed.

### 3. Run

```bash
uvicorn main:app --reload --port 8000
```

The scheduler starts together with the server and sends the broadcast every day at 22:00 (server local time). The server must stay running for scheduled sends to happen.

## Testing

**Trigger a broadcast manually**

```bash
curl http://localhost:8000/broadcast
# {"status":"sent"}
```

You can also open `http://localhost:8000/docs` for the interactive Swagger UI.

> **Heads up:** `/broadcast` sends to **every follower** of the bot and counts against your LINE message quota. Use a separate test channel with only your own account added.
> The endpoint returns `{"status":"sent"}` even if the weather lookup failed (in that case nothing is sent), so confirm by checking your LINE app.

**Check the weather message without sending anything to LINE**

```bash
python -c "from services.weather_forecast import get_default_forecast, get_random_quotes; print(get_default_forecast()); print(get_random_quotes())"
```

**Test the scheduler**

Temporarily change the time in `main.py` (`schedule.every().day.at("22:00")`) to one or two minutes from now, restart the server, and wait for the message. Change it back afterwards.

## Roadmap

- [ ] Let users set their own country/city and store it in a database (SQL Server planned)
- [ ] Add a LINE webhook endpoint (`/callback`) to handle user messages (requires ngrok or a public URL for local development)
- [ ] Send personalized forecasts per user instead of one broadcast
- [ ] Move the scheduler out of the web process to avoid duplicate sends when running multiple workers
- [ ] Load configuration from environment variables
- [ ] Add automated tests and Docker support