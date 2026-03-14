import json
from contextlib import asynccontextmanager
from pathlib import Path

from fastapi import FastAPI
from linebot import LineBotApi, WebhookHandler
from sqlalchemy import Engine, create_engine


@asynccontextmanager
async def init_resources(app: FastAPI):
    base_path = Path(__file__).resolve().parent
    file_path = base_path / "config.json"
    with open(file_path, 'r') as file:
      data = json.load(file)
    
    app.state.db_engine = get_mssql_engine(data["mssql"])
    app.state.line_config = data["linebot"]

    app.state.linebot_api = LineBotApi(data["linebot"]["token"])
    app.state.linebot_handler = WebhookHandler(data["linebot"]["secret"])
    yield
    
    app.state.db_engine.dispose()
    
def get_mssql_engine(setting: dict) -> Engine:
  db_host = setting['db_host']
  db_name = setting['db_name']
  account = setting['account']
  password = setting['password']

  connection_string = f"mssql+pyodbc://{account}:{password}@{db_host}/{db_name}?driver=ODBC+Driver+18+for+SQL+Server&Encrypt=no"
  return create_engine(connection_string)



