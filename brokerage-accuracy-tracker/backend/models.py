from sqlalchemy import Column, Integer, String, Float, Date
from sqlalchemy.ext.declarative import declarative_base

Base = declarative_base()


class Brokerage(Base):
    __tablename__ = "brokerages"

    id = Column(Integer, primary_key=True)
    name = Column(String, unique=True)


class Stock(Base):
    __tablename__ = "stocks"

    id = Column(Integer, primary_key=True)
    symbol = Column(String, unique=True)
    company_name = Column(String)


class Recommendation(Base):
    __tablename__ = "recommendations"

    id = Column(Integer, primary_key=True)
    brokerage_id = Column(Integer)
    stock_id = Column(Integer)
    rating = Column(String)
    target = Column(Float)
    call_date = Column(Date)
    cmp = Column(Float)
