import json
import os
from contextlib import asynccontextmanager
from pathlib import Path

from fastapi import FastAPI
from linebot import LineBotApi, WebhookHandler


def _load_config_file(file_path: Path) -> dict:
    if not file_path.exists():
        return {}
    with open(file_path, "r", encoding="utf-8") as file:
        return json.load(file)

def get_linebot_config(base_path: Path | None = None) -> dict:
    root = base_path or Path(__file__).resolve().parent
    file_path = root / "config.json"
    data = _load_config_file(file_path)
    file_linebot = data.get("linebot") or {}

    token = os.getenv("LINE_CHANNEL_ACCESS_TOKEN") or file_linebot.get("token")
    secret = os.getenv("LINE_CHANNEL_SECRET") or file_linebot.get("secret")

    if not token or not secret:
        raise ValueError(
            "Missing LINE_CHANNEL_ACCESS_TOKEN or LINE_CHANNEL_SECRET in environment"
            " variables or config.json"
        )
    return {
        "token": token,
        "secret": secret
    }

@asynccontextmanager
async def init_resources(app: FastAPI):
  base_path = Path(__file__).resolve().parent
  line_config = get_linebot_config(base_path)

  app.state.line_config = line_config
  app.state.linebot_api = LineBotApi(line_config["token"])
  app.state.linebot_handler = WebhookHandler(line_config["secret"])
  yield