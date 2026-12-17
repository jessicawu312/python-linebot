from linebot import LineBotApi
from linebot.models import TextSendMessage

from services.weather_forecast import get_default_forecast, get_random_quotes
from utils.dependencies import get_linebot_config


def send_weather_broadcast(linebot: LineBotApi) -> bool:
    weather = get_default_forecast()
    quote = get_random_quotes()

    if weather is None:
        return False

    linebot.broadcast(
        TextSendMessage(text=f"📢 溫度預報\n{weather}\n\n{quote}")
    )
    return True


def main() -> None:
    line_config = get_linebot_config()
    linebot = LineBotApi(line_config["token"])
    send_weather_broadcast(linebot)


if __name__ == "__main__":
    main()