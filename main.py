import threading
import time

import schedule
from fastapi import FastAPI, Request
from linebot.models import TextSendMessage

from services.weather_forecast import get_default_forecast, get_random_quotes
from utils.dependencies import init_resources

app = FastAPI(lifespan=init_resources)


# weather broadcast job
def broadcast_weather_job(app: FastAPI):
    linebot = app.state.linebot_api

    weather = get_default_forecast()
    quote = get_random_quotes()

    if weather is not None:
        linebot.broadcast(
            TextSendMessage(text=f"📢 溫度預報\n{weather}\n\n{quote}")
        )


# Manual trigger API
@app.get("/broadcast")
def broadcast_weather(request: Request):
    broadcast_weather_job(request.app)
    return {"status": "sent"}


# Scheduler loop
def run_scheduler(app: FastAPI):

    schedule.every().day.at("22:00").do(broadcast_weather_job, app)

    while True:
        schedule.run_pending()
        time.sleep(1)


# Start scheduler thread for broadcast at 22:00 every day
threading.Thread(
    target=run_scheduler,
    args=(app,),
    daemon=True
).start()