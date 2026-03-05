from sqlalchemy import Column, Integer, String, Float, Boolean
from database import Base

class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True)
    telegram_id = Column(String, unique=True)
    username = Column(String)
    balance = Column(Float, default=0)
    is_admin = Column(Boolean, default=False)

class Product(Base):
    __tablename__ = "products"
    id = Column(Integer, primary_key=True)
    title = Column(String)
    description = Column(String)
    price = Column(Float)
    seller_id = Column(Integer)

class Deal(Base):
    __tablename__ = "deals"
    id = Column(Integer, primary_key=True)
    buyer_id = Column(Integer)
    seller_id = Column(Integer)
    product_id = Column(Integer)
    price = Column(Float)
    status = Column(String, default="waiting_payment")  # waiting_payment, paid, completed, dispute
    escrow = Column(Float, default=0)
