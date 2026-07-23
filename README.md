# 📈 Stock Market API using FastAPI

A REST API built with **FastAPI** that provides real-time stock market data using the **Yahoo Finance (yfinance)** library. The API allows users to retrieve live stock prices, compare stocks, calculate technical indicators, and access company information through easy-to-use endpoints.

---

## 🚀 Features

* 📊 Get live stock prices
* 🔄 Compare two stocks
* 📉 Calculate Relative Strength Index (RSI)
* 📈 Calculate 20-Day Moving Average (MA)
* 🏢 Retrieve company information
* 📅 Calculate daily percentage price change
* 💹 Generate simple Buy/Sell signals
* 📖 Interactive API documentation with Swagger UI

---

## 🛠️ Tech Stack

* **Python**
* **FastAPI**
* **Uvicorn**
* **yfinance**
* **Pandas**
* **NumPy**
* **Swagger UI (OpenAPI)**

---

## 📂 Project Structure

```text
Stock-Market-FastAPI/
│
├── main.py
├── requirements.txt
├── README.md
├── .gitignore
└── screenshots/
```

---

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/Stock-Market-FastAPI.git
```

### 2. Navigate to the project

```bash
cd Stock-Market-FastAPI
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the application

```bash
python -m uvicorn main:app --reload
```

The server will start at:

```text
http://127.0.0.1:8000
```

---

## 📖 API Documentation

After starting the server, open:

### Swagger UI

```text
http://127.0.0.1:8000/docs
```

### ReDoc

```text
http://127.0.0.1:8000/redoc
```

---

# 📌 API Endpoints

| Method | Endpoint                     | Description                     |
| ------ | ---------------------------- | ------------------------------- |
| GET    | `/`                          | API health check                |
| GET    | `/live/{symbol}`             | Get live stock price            |
| GET    | `/compare/{stock1}/{stock2}` | Compare two stocks              |
| GET    | `/rsi/{symbol}`              | Calculate 14-day RSI            |
| GET    | `/ma/{symbol}`               | Calculate 20-Day Moving Average |
| GET    | `/company/{symbol}`          | Get company information         |
| GET    | `/change/{symbol}`           | Daily percentage price change   |
| GET    | `/signal/{symbol}`           | Buy/Sell signal based on MA20   |

---

## 📌 Example Requests

### Live Price

```http
GET /live/RELIANCE.NS
```

Example Response

```json
{
  "symbol": "RELIANCE.NS",
  "live_price": 1542.85
}
```

---

### Compare Stocks

```http
GET /compare/AAPL/MSFT
```

Example Response

```json
{
  "AAPL": 211.53,
  "MSFT": 518.41
}
```

---

### RSI

```http
GET /rsi/TCS.NS
```

Example Response

```json
{
  "RSI": 62.48
}
```

---

## 📷 Screenshots

Add screenshots of your API inside the `screenshots` folder.

Example:

* Swagger UI
* Live Price API
* Compare API
* RSI API
* Company Information API

---

## 📊 Supported Symbols

| Asset     | Symbol        |
| --------- | ------------- |
| Nifty 50  | `^NSEI`       |
| Sensex    | `^BSESN`      |
| Bitcoin   | `BTC-USD`     |
| Ethereum  | `ETH-USD`     |
| Apple     | `AAPL`        |
| Microsoft | `MSFT`        |
| Tesla     | `TSLA`        |
| Reliance  | `RELIANCE.NS` |
| TCS       | `TCS.NS`      |
| Wipro     | `WIPRO.NS`    |

---

## 🔮 Future Improvements

* Historical stock price endpoint
* MACD indicator
* Bollinger Bands
* Exponential Moving Average (EMA)
* Candlestick chart data
* PostgreSQL integration
* JWT Authentication
* Docker support
* Unit testing with Pytest
* Deployment on Render or Railway

---

## 👨‍💻 Author

**Rishi Khandelwal**

* Python Developer
* Data Analyst
* FastAPI Enthusiast

If you found this project useful, consider giving it a ⭐ on GitHub!
