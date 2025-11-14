# -------------------------------------------- EL PYTHONCITO XD 🐍🐍🐍🐍!!!! Just keep going 😎!!!!
import requests
from twilio.rest import Client
from random import randint
import os

# ---------------------------- API ALPHAVANTAGE 🌐🪙💱
STOCK = "TSLA"
COMPANY_NAME = "Tesla Inc"
API_KEY = os.environ.get("api_key")
url_trading = f'https://www.alphavantage.co/query'

parameters = {
    "function": "TIME_SERIES_DAILY",
    "symbol": STOCK,
    "apikey": API_KEY
}

# ---------------------------- API NEWS 🌐📰
API_KEY_NEWS = os.environ.get("api_key_news")
url_news = "https://newsapi.org/v2/everything"

date_new = ""

parameters_ = {
    "q": "tesla",
    "from": date_new,
    "sortBy": "publishedAt",
    "apiKey": API_KEY_NEWS
}

# ------------------------------- TWILIO API 🌐📨
ACCOUNT_SID = os.environ.get("account_sid")
AUTH_TOKEN = os.environ.get("auth_token")
TWILIO_PHONE_NUMBER = os.environ.get("twilio_phone_number")
MY_PHONE_NUMBER = os.environ.get("my_phone_number")


def get_trading_data():
    """This function retrieves data on Tesla stock prices."""
    global date_new

    r = requests.get(url=url_trading, params=parameters)
    data_trading = r.json()

    dates_t = [date for date in data_trading["Time Series (Daily)"]]
    del dates_t[2:]

    l_day = data_trading["Time Series (Daily)"][dates_t[0]]  # Last Day
    p_day = data_trading["Time Series (Daily)"][dates_t[1]]  # Penultimate Day

    date_new = l_day

    open_p_day = round(float(p_day["1. open"]), 2)  # Value at which the stock opened
    close_l_day = round(float(l_day["4. close"]), 2)  # Value at which the stock closed

    diff = round(close_l_day - open_p_day, 2)  # Difference between the two values
    # percent = round((diff * 100) / close_l_day, 2)  # Percent

    percent = -9.7

    if percent >= 5:
        new = get_news()
        data_to_whats = ["🔺", percent, new]
        send_whatsapp(data_to_whats)

    elif percent <= -5:
        new = get_news()
        data_to_whats = ["🔻", percent, new]
        send_whatsapp(data_to_whats)
    else:
        print(f"Without major news, the percentage is {percent}%")


def get_news():
    """This feature gets you the latest Tesla news."""
    r = requests.get(url=url_news, params=parameters_)
    data_news = r.json()

    len_article = len(data_news["articles"])

    article = data_news["articles"][randint(0, len_article - 1)]
    title = article["title"]
    description = article["description"]

    return f"*Headline:* {title}\n*Brief:* {description}"


def send_whatsapp(body_message: list):
    """This function sends a notification to Whatsapp."""
    client = Client(ACCOUNT_SID, AUTH_TOKEN)

    message = client.messages.create(
        from_=f'whatsapp:{TWILIO_PHONE_NUMBER}',
        body=f'TSLA: {body_message[0]}{body_message[1]}%\n'
             f'{body_message[2]}\n\n'
             f'El Pythoncito XD🐍🪙!!!',
        to=f'whatsapp:{MY_PHONE_NUMBER}'
    )


get_trading_data()
