from sqlalchemy import Column, Integer, String, Float, DateTime, Boolean, Text
from .connection import Base
from datetime import datetime

class SocialMediaAccount(Base):
    __tablename__ = "social_media_accounts"
    
    id = Column(Integer, primary_key=True, index=True)
    username = Column(String(100), unique=True, index=True)
    platform = Column(String(50))  # 'instagram' o 'facebook'
    followers = Column(Integer, default=0)
    engagement_rate = Column(Float, default=0.0)
    category = Column(String(100))
    created_at = Column(DateTime, default=datetime.utcnow)

class AnalysisResult(Base):
    __tablename__ = "analysis_results"
    
    id = Column(Integer, primary_key=True, index=True)
    account_id = Column(Integer, index=True)
    analysis_type = Column(String(100))
    results = Column(Text)  # JSON como string
    recommendations = Column(Text)
    created_at = Column(DateTime, default=datetime.utcnow)