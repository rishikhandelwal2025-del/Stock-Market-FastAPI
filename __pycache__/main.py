from fastapi import FastAPI
import yfinance as yf

app = FastAPI()    #it is creating backend application


@app.get("/")   
def home():
    return {
        "message": "Stock Market API Working"
    }


@app.get("/live/{symbol}")  #GET request API dynamic stock symbol input
def get_live_stock(symbol: str):

    stock = yf.Ticker(symbol)  #This connects with: Yahoo Finance

    data = stock.history(period="1d")

    if data.empty:
        return {
            "error": "Invalid Stock Symbol"
        }

    live_price = data["Close"].iloc[-1]

    return {
        "symbol": symbol,
        "live_price": round(float(live_price), 2)
    }

#comparing two stocks
@app.get("/compare/{stock1}/{stock2}")
def compare(stock1: str, stock2: str):

    s1 = yf.Ticker(stock1)
    s2 = yf.Ticker(stock2)

    p1 = s1.history(period="1d")["Close"].iloc[-1]
    p2 = s2.history(period="1d")["Close"].iloc[-1]

    return {
        stock1: round(float(p1),2),
        stock2: round(float(p2),2)

    }


#RSI indicator
@app.get("/rsi/{symbol}")
def rsi(symbol: str):

    stock = yf.Ticker(symbol)

    data = stock.history(period="6mo")

    delta = data["Close"].diff()

    gain = delta.where(delta > 0, 0)
    loss = -delta.where(delta < 0, 0)

    avg_gain = gain.rolling(14).mean()
    avg_loss = loss.rolling(14).mean()

    rs = avg_gain / avg_loss

    rsi = 100 - (100 / (1 + rs))

    return {
        "RSI": round(float(rsi.iloc[-1]), 2)
    }

#Moving Average API
@app.get("/ma/{symbol}")
def moving_average(symbol: str):

    stock = yf.Ticker(symbol)

    data = stock.history(period="3mo")

    ma20 = data["Close"].rolling(20).mean().iloc[-1]

    return {
        "symbol": symbol,
        "20_day_ma": round(float(ma20), 2)
    }

# Add Company Information

@app.get("/company/{symbol}")
def company_info(symbol: str):

    stock = yf.Ticker(symbol)

    info = stock.info

    return {
        "company": info.get("longName"),
        "sector": info.get("sector"),
        "industry": info.get("industry"),
        "market_cap": info.get("marketCap")
    }

# daily change
@app.get("/change/{symbol}")
def change(symbol: str):

    stock = yf.Ticker(symbol)

    data = stock.history(period="5d")

    current = data["Close"].iloc[-1]
    previous = data["Close"].iloc[-2]

    change_percent = ((current - previous) / previous) * 100

    return {
        "symbol": symbol,
        "change_percent": round(float(change_percent), 2)
    }

# Add Buy/Sell Signal

@app.get("/signal/{symbol}")
def signal(symbol: str):

    stock = yf.Ticker(symbol)

    data = stock.history(period="3mo")

    price = data["Close"].iloc[-1]

    ma20 = data["Close"].rolling(20).mean().iloc[-1]

    signal = "BUY" if price > ma20 else "SELL"

    return {
        "symbol": symbol,
        "price": round(float(price),2),
        "ma20": round(float(ma20),2),
        "signal": signal
    }



# swagger ui (http://127.0.0.1:8000/docs)
'''
^NSEI → ^NSEI
^BSESN → ^BSESN
Bitcoin → BTC-USD
Ethereum → ETH-USD
AAPL → AAPL
MSFT → MSFT
TSLA → TSLA
RELIANCE → RELIANCE.NS
TCS → TCS.NS
WIPRO → WIPRO.NS
'''

'''
python -m uvicorn main:app --reload
http://127.0.0.1:8000/docs
'''