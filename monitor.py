import os
import requests
import pytse_client as tse

BOT_TOKEN = os.environ["TELEGRAM_BOT_TOKEN"]
CHAT_ID = os.environ["TELEGRAM_CHAT_ID"]

CUSTOM_SYMBOLS = [
    # فلزات و معادن
    "فولاد",
    "فملی",
    "فخوز",
    "کاوه",
    "هرمز",
    "ارفع",
    "فجر",
    "فایرا",
    "فسپا",
    "کویر",
    "کگل",
    "کچاد",
    "ومعادن",
    "کگهر",
    "کنور",
    "کروی",
    "فزرین",
    "کاما",
    "کبافق",
    "اپال",
    "فاذر",
    "فنفت",
    # پالایشی و پتروشیمی
    "نوری",
    "پارس",
    "زاگرس",
    "شپدیس",
    "جم",
    "مارون",
    "آریا",
    "بوعلی",
    "شاراک",
    "شگویا",
    "شپنا",
    "شبندر",
    "شتران",
    "شبریز",
    "شاوان",
    "شراز",
    "شبهرن",
    "شپاکسا",
    "شگل",
    "شکام",
    "شمواد",
    "شملی",
    "شلعاب",
    # بانکی، هلدینگ و سرمایه‌گذاری
    "وبملت",
    "وتجارت",
    "وبصادر",
    "وپاسار",
    "ونوین",
    "سامان",
    "وپست",
    "وکار",
    "دی",
    "وسینا",
    "وغدیر",
    "وصندوق",
    "وامید",
    "وبانک",
    "تاصیکو",
    "شستا",
    "پارسان",
    "سرمایه",
    "وسبحان",
    "وصنعت",
    # سیمان
    "ستران",
    "سشرق",
    "سفارس",
    "سآبیک",
    "سصوفی",
    "ساروم",
    "سغرب",
    "سبجنو",
    "سخاش",
    "سکارون",
    # دارویی، غذایی و کشاورزی
    "دسبحان",
    "دالبر",
    "دتماد",
    "تیپیکو",
    "برکت",
    "والبر",
    "دکیمی",
    "کیمیدارو",
    "دفرا",
    "دپارس",
    "غکورش",
    "غدانه",
    "سپید",
    "غمارگ",
    "غشهداب",
    "غپاک",
    "غصینو",
    "بهپاک",
    "تبرک",
    "غپینو",
    "زفکا",
    "زقیام",
    "زگلدشت",
    "زشگزا",
    "زملارد",
    "زبینا",
    "تلیسه",
    "زپارس",
    "زشریف",
    # خودرو و قطعه
    "خودرو",
    "خساپا",
    "خگستر",
    "خپارس",
    "خزامیا",
    "خاور",
    "خبهمن",
    "خفنر",
    "ختور",
    "خکمک",
    "خریخت",
    "ختراک",
    "خکار",
    "خمحور",
    "خنصیر",
    "خشرق",
    "ختوقا",
    "خاذین",
    "خچرخش",
    "خوساز",
    # پرداخت، فناوری و مخابرات
    "آپ",
    "آسان",
    "پرداخت",
    "رافزا",
    "سیستم",
    "مداران",
    "سپیدار",
    "رکیش",
    "مفاخر",
    "توسن",
    # بیمه
    "بپاس",
    "البرز",
    "آسیا",
    "دانا",
    "کوثر",
    "ملت",
    "پارسیان",
    "وحکمت",
    "نوین",
    "میهن",
    # نیروگاهی و برق
    "بمپنا",
    "ومپنا",
    "بکهنوج",
    "بزاگرس",
    "دماوند",
    "وهور",
    "آبادا",
    "بپیوند",
    "بجهرم",
    "بترانس",
    "بکابل",
    # حمل‌ونقل و لجستیک
    "حکشتی",
    "حتاید",
    "حریل",
    "حسینا",
    "حگهر",
    "حپرتو",
    "حآسا",
    "حآفرین",
    "حخزر",
    "حپارس",
    # ساختمان و انبوه‌سازی
    "ثامید",
    "ثفارس",
    "ثاخت",
    "ثتران",
    "ثپردیس",
    "ثشاهد",
    "ثنوسا",
    "ثشرق",
    "ثعمرا",
    "ثرود",
    # سایر صنایع، لاستیک، کاشی و شیشه
    "پکرمان",
    "پسهند",
    "پتایر",
    "پیزد",
    "پاسا",
    "کساوه",
    "کپارس",
    "کخاک",
    "کترام",
    "کچینی",
    "تایرا",
    "تپمپی",
    "تکمبا",
    "انتخاب",
    "کتوکا",
    "کسرام",
]

# --- تنظیمات پیش‌صف خرید ---
MIN_AVG_1M_VOLUME = 1_000_000
PRE_QUEUE_VOL_MULT = 1.2
FULL_SPIKE_VOL_MULT = 1.5
EARLY_INFLOW_THRESHOLD = 100_000_000
HEAVY_INFLOW_THRESHOLD = 500_000_000
HEAVY_OUTFLOW_THRESHOLD = 500_000_000
MIN_CAPITA_RATIO = 1.08
MAX_PCT_FOR_PRE_QUEUE = 4.5


def send_telegram(text: str) -> None:
  url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
  res = requests.post(
      url,
      json={"chat_id": CHAT_ID, "text": text, "parse_mode": "HTML"},
      timeout=20,
  )
  res.raise_for_status()


def main() -> None:
  symbols = list(dict.fromkeys(CUSTOM_SYMBOLS))
  alerts = []
  checked_count = 0
  skipped_count = 0

  for sym in symbols:
    try:
      ticker = tse.Ticker(sym)
      df = ticker.history
      client_df = ticker.client_types

      if df is None or len(df) < 67 or client_df is None or client_df.empty:
        skipped_count += 1
        continue

      vol_today = float(df["volume"].iloc[-1] or 0)
      avg_1m = float(df["volume"].iloc[-22:-1].mean() or 0)
      avg_3m = float(df["volume"].iloc[-66:-1].mean() or 0)

      if avg_1m < MIN_AVG_1M_VOLUME:
        skipped_count += 1
        continue

      checked_count += 1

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

      vol_ratio_1m = (vol_today / avg_1m) if avg_1m else 0
      vol_ratio_3m = (vol_today / avg_3m) if avg_3m else 0

      pre_queue_buy = (
          net_money >= EARLY_INFLOW_THRESHOLD
          and vol_today >= PRE_QUEUE_VOL_MULT * avg_1m
          and vol_today > avg_3m
          and capita_ratio >= MIN_CAPITA_RATIO
          and 0 < pct <= MAX_PCT_FOR_PRE_QUEUE
      )
      vol_spike_1_5x = vol_today >= (FULL_SPIKE_VOL_MULT * avg_1m)
      heavy_inflow = net_money >= HEAVY_INFLOW_THRESHOLD
      money_outflow = net_money < 0 and abs(net_money) >= HEAVY_OUTFLOW_THRESHOLD

      if not (pre_queue_buy or vol_spike_1_5x or heavy_inflow or money_outflow):
        continue

      tags = []
      if pre_queue_buy:
        tags.append("🎯 کمین پیش‌صف خرید")
      if heavy_inflow:
        tags.append("💰 ورود سنگین پول")
      if vol_spike_1_5x:
        tags.append(f"🚀 جهش حجم ({vol_ratio_1m:.2f}x ماهانه)")
      if money_outflow:
        tags.append("🔻 خروج پول")

      flow_label = "ورود پول حقیقی" if net_money >= 0 else "خروج پول حقیقی"
      alerts.append(
          f"<b>{sym}</b> | تغییر قیمت: {pct:+.2f}%\n"
          f"• وضعیت: {' | '.join(tags)}\n"
          f"• حجم امروز: {int(vol_today):,} ({vol_ratio_1m:.2f}x ماهانه | {vol_ratio_3m:.2f}x سه ماهه)\n"
          f"• میانگین ۱ ماهه: {int(avg_1m):,} | ۳ ماهه: {int(avg_3m):,}\n"
          f"• {flow_label}: {int(net_money):,}\n"
          f"• سرانه خرید: {int(buy_capita):,} | فروش: {int(sell_capita):,} (نسبت: {capita_ratio:.2f})"
      )
    except Exception:
      skipped_count += 1
      continue

  print(
      f"Summary -> Total: {len(symbols)} | Checked: {checked_count} | "
      f"Skipped/Error: {skipped_count} | Alerts: {len(alerts)}"
  )

  if alerts:
    chunk = ""
    for item in alerts:
      candidate = f"{chunk}\n\n{item}" if chunk else item
      if len(candidate) > 3800:
        send_telegram(chunk)
        chunk = item
      else:
        chunk = candidate
    if chunk:
      send_telegram(chunk)


if __name__ == "__main__":
  main()
