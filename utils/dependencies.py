import json
from contextlib import asynccontextmanager
from pathlib import Path

from fastapi import FastAPI
from linebot import LineBotApi, WebhookHandler


@asynccontextmanager
async def init_resources(app: FastAPI):
    base_path = Path(__file__).resolve().parent
    file_path = base_path / "config.json"
    with open(file_path, 'r') as file:
      data = json.load(file)
    
    app.state.line_config = data["linebot"]
    app.state.linebot_api = LineBotApi(data["linebot"]["token"])
    app.state.linebot_handler = WebhookHandler(data["linebot"]["secret"])
    yield