import os
import requests
import pytse_client as tse

BOT_TOKEN = os.environ["TELEGRAM_BOT_TOKEN"]
CHAT_ID = os.environ["TELEGRAM_CHAT_ID"]

SYMBOLS = [
    # نمادهای قبلی
    "خودرو",
    "خساپا",
    "فولاد",
    "فملی",
    "شستا",
    "وبملت",
    # نمادهای درخواستی شما
    "فسپا",
    "اطلس",
    "سیمکات",
    "اکتان",
    "احیا",
    # نمادهای شاخص و پرتراکنش اضافه شده
    "فارس",
    "وغدیر",
    "شپنا",
    "کچاد",
    "کگل",
    "رمپنا",
    "خپارس",
]

MIN_AVG_1M_VOLUME = 5_000_000


def send_telegram(text: str) -> None:
  url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
  res = requests.post(
      url,
      json={"chat_id": CHAT_ID, "text": text, "parse_mode": "HTML"},
      timeout=20,
  )
  res.raise_for_status()


def main() -> None:
  alerts = []
  for sym in SYMBOLS:
    try:
      ticker = tse.Ticker(sym)
      df = ticker.history
      client_df = ticker.client_types

      if df is None or len(df) < 22 or client_df is None or client_df.empty:
        continue

      vol_today = float(df["volume"].iloc[-1] or 0)
      vol_prev = float(df["volume"].iloc[-2] or 0)
      avg_1m = float(df["volume"].iloc[-22:-1].mean() or 0)
      if avg_1m < MIN_AVG_1M_VOLUME:
        continue

      close_today = float(df["close"].iloc[-1] or 0)
      close_prev = float(df["close"].iloc[-2] or 0)
      pct = ((close_today - close_prev) / close_prev * 100) if close_prev else 0

      c = client_df.iloc[-1]
      buy_val = float(c.get("individual_buy_value", 0) or 0)
      sell_val = float(c.get("individual_sell_value", 0) or 0)
      buy_cnt = float(c.get("individual_buy_count", 0) or 0)
      sell_cnt = float(c.get("individual_sell_count", 0) or 0)

      net_money = buy_val - sell_val
      buy_capita = (buy_val / buy_cnt) if buy_cnt else 0
      sell_capita = (sell_val / sell_cnt) if sell_cnt else 0
      capita_ratio = (buy_capita / sell_capita) if sell_capita else 0

      if net_money > 0 and vol_today > avg_1m and vol_today > vol_prev:
        warn = (
            "\n⚠️ سرانه خرید از فروش کمتر است" if capita_ratio < 1.0 else ""
        )
        alerts.append(
            f"🟢 <b>{sym}</b> | تغییر قیمت: {pct:+.2f}%\n"
            f"• حجم امروز: {int(vol_today):,} (دیروز: {int(vol_prev):,})\n"
            f"• میانگین ۱ ماهه: {int(avg_1m):,}\n"
            f"• ورود پول حقیقی: {int(net_money):,}\n"
            f"• سرانه خرید: {int(buy_capita):,} (نسبت: {capita_ratio:.2f})"
            f"{warn}"
        )
    except Exception:
      continue

  if alerts:
    send_telegram("\n\n".join(alerts))


if __name__ == "__main__":
  main()
