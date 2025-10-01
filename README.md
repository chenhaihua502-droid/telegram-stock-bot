# 📈 Telegram 日本股市机器人

一个自动每小时推送日本股票行情的 Telegram 机器人。

---

## 功能
- 每小时获取一次日本股市行情
- 自动发送到 Telegram 频道
- 可自由修改追踪的股票代码（如 7203.T 丰田、6758.T 索尼、^N225 日经225）

---

## 部署方式

### 1. Fork 项目
点击右上角 **Fork**，复制到你的 GitHub。

### 2. 部署到 Railway
- 打开 [Railway](https://railway.app/)，新建项目。
- 选择 **Deploy from GitHub repo**，绑定你 Fork 的仓库。
- 添加环境变量：
  - `TELEGRAM_TOKEN` = 你的 Bot Token
  - `CHANNEL_ID` = 你的频道 ID（例：`@mychannel`）
- 保存后，Railway 会自动运行机器人。

### 3. 测试
初次测试可以在 `main.py` 中把：
```python
schedule.every(1).hours.do(send_stock_update)
```
改成：
```python
schedule.every(1).minutes.do(send_stock_update)
```
这样每分钟推送一次，确认正常后再改回每小时。

---

## 股票代码参考
- 丰田：`7203.T`
- 索尼：`6758.T`
- 日经225指数：`^N225`

更多股票代码可在 Yahoo Finance 搜索。
