from sqlalchemy import Column, Integer, String, Float
from database import Base

class Stock(Base):
    __tablename__ = "stocks"

    id = Column(Integer, primary_key=True, index=True)
    symbol = Column(String, unique=True, index=True)
    company = Column(String)
    price = Column(Float)


class Portfolio(Base):
    __tablename__ = "portfolio"

    id = Column(Integer, primary_key=True, index=True)
    symbol = Column(String)
    quantity = Column(Integer)
    buy_price = Column(Float)