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

# --- تنظیمات اصلی ---
MIN_AVG_1M_VOLUME = 1_000_000
MIN_INFLOW_BEFORE_SELL_QUEUE = 150_000_000
MIN_OUTFLOW_BEFORE_SELL_QUEUE = 300_000_000
MIN_PCT_FOR_SELL_PRESSURE = -5.0
MIN_CAPITA_RATIO = 1.05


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
  candidates = []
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
      pct = ((close_today - close_prev) / close_prev * 100) if close_prev else 0.0

      c = client_df.iloc[-1]
      buy_val = float(c.get("individual_buy_value", 0) or 0)
      sell_val = float(c.get("individual_sell_value", 0) or 0)
      buy_cnt = float(c.get("individual_buy_count", 0) or 0)
      sell_cnt = float(c.get("individual_sell_count", 0) or 0)

      net_money = buy_val - sell_val
      buy_capita = (buy_val / buy_cnt) if buy_cnt > 0 else 0.0
      sell_capita = (sell_val / sell_cnt) if sell_cnt > 0 else 0.0

      has_valid_ratio = sell_capita > 0
      capita_ratio = (buy_capita / sell_capita) if has_valid_ratio else 0.0

      vol_above_both_avgs = (vol_today > avg_1m) and (vol_today > avg_3m)
      vol_ratio_1m = (vol_today / avg_1m) if avg_1m else 0.0
      vol_ratio_3m = (vol_today / avg_3m) if avg_3m else 0.0

      inflow_before_sell_queue = (
          vol_above_both_avgs
          and net_money >= MIN_INFLOW_BEFORE_SELL_QUEUE
          and MIN_PCT_FOR_SELL_PRESSURE <= pct < 0
      )
      outflow_before_sell_queue = (
          vol_above_both_avgs
          and net_money <= -MIN_OUTFLOW_BEFORE_SELL_QUEUE
          and pct <= 0
      )

      if not (inflow_before_sell_queue or outflow_before_sell_queue):
        continue

      score = 0.0
      if inflow_before_sell_queue:
        score += (vol_ratio_1m + vol_ratio_3m) * 10
        score += (capita_ratio if has_valid_ratio else 1.0) * 15
        if has_valid_ratio and capita_ratio >= MIN_CAPITA_RATIO:
          score += 20

      tags = []
      if inflow_before_sell_queue:
        tags.append("🟢 ورود پول قبل از صف فروش سنگین")
      if outflow_before_sell_queue:
        tags.append("🔴 هشدار خروج پول قبل از صف فروش سنگین")

      flow_label = "ورود پول حقیقی" if net_money >= 0 else "خروج پول حقیقی"
      ratio_text = (
          f"نسبت: {capita_ratio:.2f}" if has_valid_ratio else "نسبت: نامشخص"
      )
      warn = (
          "\n⚠️ سرانه خرید از فروش کمتر است"
          if (has_valid_ratio and capita_ratio < 1.0)
          else ""
      )

      msg = (
          f"<b>{sym}</b> | تغییر قیمت: {pct:+.2f}%\n"
          f"• وضعیت: {' | '.join(tags)}\n"
          f"• حجم امروز: {int(vol_today):,} ({vol_ratio_1m:.2f}x ماهانه | {vol_ratio_3m:.2f}x سه ماهه)\n"
          f"• میانگین ۱ ماهه: {int(avg_1m):,} | ۳ ماهه: {int(avg_3m):,}\n"
          f"• {flow_label}: {int(net_money):,}\n"
          f"• سرانه خرید: {int(buy_capita):,} | فروش: {int(sell_capita):,} ({ratio_text})"
          f"{warn}"
      )
      candidates.append((score, inflow_before_sell_queue, msg))
    except Exception:
      skipped_count += 1
      continue

  candidates.sort(
      key=lambda x: (x[1], x[0]),
      reverse=True,
  )
  alerts = [item[2] for item in candidates]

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
