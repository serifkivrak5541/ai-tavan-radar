import json
from datetime import datetime, timezone

MAX_AGE_MINUTES = 20
SNAPSHOT = "data/market_snapshot.json"

def check_snapshot():
    try:
        with open(SNAPSHOT, encoding="utf-8") as f:
            data = json.load(f)
    except (OSError, json.JSONDecodeError):
        return None, "Piyasa verisi bulunamadı."

    stamp = data.get("timestamp")
    if not stamp:
        return None, "Veri zaman damgası eksik."

    try:
        dt = datetime.fromisoformat(
            stamp.replace("Z", "+00:00")
        )
        if dt.tzinfo is None:
            return None, "Saat dilimi belirtilmemiş."
        age = (
            datetime.now(timezone.utc) - dt.astimezone(timezone.utc)
        ).total_seconds() / 60
    except ValueError:
        return None, "Zaman damgası geçersiz."

    if age < 0 or age > MAX_AGE_MINUTES:
        return None, f"Veri eski veya geçersiz: {age:.1f} dakika."

    stocks = data.get("stocks")
    if not isinstance(stocks, list) or not stocks:
        return None, "Hisse verisi boş."

    return data, f"Veri kontrolü geçti: {age:.1f} dakika."

def main():
    data, message = check_snapshot()
    print(message)

    if data is None:
        print("CANLI ADAY YAYINLANMADI.")
        return

    print("Veri alındı. Kaynak ve kapsam doğrulaması bekleniyor.")
    print("Hisse sayısı:", len(data["stocks"]))
    print("Henüz yatırım sinyali üretilmiyor.")

if __name__ == "__main__":
    main()
