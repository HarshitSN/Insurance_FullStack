from sqlalchemy import Column, Integer, String, ForeignKey, DateTime, Text, Float
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from app.db.session import Base

class Claim(Base):
    __tablename__ = "claims"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), nullable=False)
    policy_id = Column(Integer, ForeignKey("policies.id", ondelete="CASCADE"), nullable=False)
    
    amount_requested = Column(Float, nullable=False)
    description = Column(Text, nullable=False)
    status = Column(String(50), default="pending") # 'pending', 'approved', 'rejected'
    
    document_url = Column(String(500), nullable=True) # mock path to attachment

    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())

    user = relationship("User", back_populates="claims")
    policy = relationship("Policy", back_populates="claims")
