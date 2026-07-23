import yfinance as yf

print("Program started")

def full_analysis(symbol: str):
    stock = yf.Ticker(symbol)

    data = stock.history(period="6mo")

    if data.empty:
        return {"error": "Invalid Stock Symbol"}

    live_price = data["Close"].iloc[-1]

    previous = data["Close"].iloc[-2]
    change_percent = ((live_price - previous) / previous) * 100

    ma20 = data["Close"].rolling(20).mean().iloc[-1]

    delta = data["Close"].diff()
    gain = delta.where(delta > 0, 0)
    loss = -delta.where(delta < 0, 0)

    avg_gain = gain.rolling(14).mean()
    avg_loss = loss.rolling(14).mean()

    rs = avg_gain / avg_loss
    rsi = 100 - (100 / (1 + rs))

    info = stock.info

    signal = "BUY" if live_price > ma20 else "SELL"

    return {
        "company": info.get("longName"),
        "sector": info.get("sector"),
        "industry": info.get("industry"),
        "market_cap": info.get("marketCap"),
        "live_price": round(float(live_price), 2),
        "daily_change_percent": round(float(change_percent), 2),
        "20_day_ma": round(float(ma20), 2),
        "RSI": round(float(rsi.iloc[-1]), 2),
        "signal": signal
    }

# CALL THE FUNCTION
result = full_analysis("jiofin.ns")

# PRINT EVERYTHING
for key, value in result.items():
    print(f"{key}: {value}")

'''
python -m uvicorn main:app --reload
http://127.0.0.1:8000/docs
'''




