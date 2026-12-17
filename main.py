from fastapi import FastAPI, Request

from push_weather import send_weather_broadcast
from utils.dependencies import init_resources

app = FastAPI(lifespan=init_resources)


@app.get("/broadcast")
def broadcast_weather(request: Request):
    sent = send_weather_broadcast(request.app.state.linebot_api)
    return {"status": "sent" if sent else "skipped_no_forecast"}