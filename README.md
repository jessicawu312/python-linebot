# python-linebot
A linebot service that broadcast notification about future weather forecast.

## Features
- Fetch weather forecasts
- Send motivational quotes
- Broadcast messages to LINE users
- Scheduled daily notifications

## Project Structure
```
python-linebot/
├── main.py
├── services/
│   └── weather_forecast.py
├── utils/
│   └── config.json
│   └── dependencies.py
│   └── open_meteo_utility.py
├── requirements.txt
└── README.md
```

## Requirements
- Python 3.12.10
- LINE Messaging API channel
- ngrok (for local webhook testing)

## Set up
### Installation
1. Create virtual environment (make sure you are using python3.12)
   ```
   python -m venv [your_venv_name]
   ```
2. Install dependencies
   ```
   source [your_venv_name]/bin/activate
   ```
   
   ```
   pip install -r requirements.txt
   ```

### Run the application
1. Start FastAPI server
   ```
   uvicorn main:app --reload --port 8000
   ```
2. Run ngrok
   ```
   ngrok http 8000 
   ```