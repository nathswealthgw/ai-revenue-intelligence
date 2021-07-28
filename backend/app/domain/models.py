from datetime import datetime
from sqlalchemy import Boolean, DateTime, Float, ForeignKey, Integer, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.infrastructure.database import Base


class User(Base):
    __tablename__ = "users"
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    email: Mapped[str] = mapped_column(String(255), unique=True, index=True)
    hashed_password: Mapped[str] = mapped_column(String(255))
    is_active: Mapped[bool] = mapped_column(Boolean, default=True)


class Lead(Base):
    __tablename__ = "leads"
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    company_name: Mapped[str] = mapped_column(String(255), index=True)
    industry: Mapped[str] = mapped_column(String(100))
    lead_score: Mapped[float] = mapped_column(Float)
    engagement_level: Mapped[float] = mapped_column(Float)
    deal_size: Mapped[float] = mapped_column(Float)
    close_probability: Mapped[float] = mapped_column(Float, default=0.0)
    churn_risk: Mapped[float] = mapped_column(Float, default=0.0)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
    activities = relationship("SalesActivity", back_populates="lead")


class SalesActivity(Base):
    __tablename__ = "sales_activities"
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    lead_id: Mapped[int] = mapped_column(ForeignKey("leads.id"))
    touchpoints_last_30d: Mapped[int] = mapped_column(Integer)
    response_time_hours: Mapped[float] = mapped_column(Float)
    meetings_booked: Mapped[int] = mapped_column(Integer)
    last_activity_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
    lead = relationship("Lead", back_populates="activities")
