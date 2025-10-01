import requests
import schedule
import time
import os
from telegram import Bot

# 从环境变量读取
TELEGRAM_TOKEN = os.environ.get("TELEGRAM_TOKEN")
CHANNEL_ID = os.environ.get("CHANNEL_ID")

bot = Bot(token=TELEGRAM_TOKEN)

def get_stock_price(symbol="7203.T"):
    """
    获取日本股票或指数行情
    symbol 示例：
    7203.T = 丰田
    6758.T = 索尼
    ^N225  = 日经225指数
    """
    url = f"https://query1.finance.yahoo.com/v8/finance/chart/{symbol}?interval=1h"
    response = requests.get(url).json()
    try:
        price = response["chart"]["result"][0]["meta"]["regularMarketPrice"]
        return price
    except:
        return None

def send_stock_update():
    symbols = ["7203.T", "6758.T", "^N225"]  # 你要追踪的股票
    message = "📈 日本股市每小时更新：\n"
    for s in symbols:
        price = get_stock_price(s)
        if price:
            message += f"{s}: {price}\n"
        else:
            message += f"{s}: 获取失败\n"
    bot.send_message(chat_id=CHANNEL_ID, text=message)

# 每小时执行一次（测试时可改成 minutes）
schedule.every(1).hours.do(send_stock_update)

if __name__ == "__main__":
    print("🤖 Bot 已启动，等待定时任务执行...")
    while True:
        schedule.run_pending()
        time.sleep(60)
