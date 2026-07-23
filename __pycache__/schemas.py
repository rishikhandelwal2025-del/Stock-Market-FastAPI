from pydantic import BaseModel

class StockCreate(BaseModel):
    symbol: str
    company: str
    price: float


class PortfolioCreate(BaseModel):
    symbol: str
    quantity: int
    buy_price: float