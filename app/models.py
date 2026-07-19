from sqlalchemy import Column, Integer, String, Float, Boolean, ForeignKey, DateTime
from sqlalchemy.sql import func
from app.database import Base

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    withdrawable_balance = Column(Float, default=0.0)

    created_at = Column(DateTime(timezone=True), server_default=func.now())
    
class Brand(Base):
    __tablename__ = "brands"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)

    created_at = Column(DateTime(timezone=True), server_default=func.now())
    
class Sale(Base):
    __tablename__ = "sales"

    id = Column(Integer, primary_key=True, index=True)

    user_id = Column(Integer, ForeignKey("users.id"))
    brand_id = Column(Integer, ForeignKey("brands.id"))

    earning = Column(Float, nullable=False)

    status = Column(String, default="pending")

    advance_paid = Column(Boolean, default=False)

    created_at = Column(DateTime(timezone=True), server_default=func.now())
    
class Payout(Base):
    __tablename__ = "payouts"

    id = Column(Integer, primary_key=True, index=True)

    sale_id = Column(Integer, ForeignKey("sales.id"))
    user_id = Column(Integer, ForeignKey("users.id"))

    payout_type = Column(String)

    amount = Column(Float)

    status = Column(String, default="success")

    created_at = Column(DateTime(timezone=True), server_default=func.now())
    
class Withdrawal(Base):
    __tablename__ = "withdrawals"

    id = Column(Integer, primary_key=True, index=True)

    user_id = Column(Integer, ForeignKey("users.id"))

    amount = Column(Float)

    status = Column(String, default="processing")

    created_at = Column(DateTime(timezone=True), server_default=func.now())
