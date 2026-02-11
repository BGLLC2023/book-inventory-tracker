from __future__ import annotations
from datetime import datetime
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import Integer, String, DateTime, ForeignKey
from sqlalchemy.orm import DeclarativeBase

class Base(DeclarativeBase):
  pass



class User(Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True, nullable=False)
    name: Mapped[str] = mapped_column(String, nullable=False)
    email: Mapped[str] = mapped_column(unique=True, index=True)
    hashed_password: Mapped[str] = mapped_column(nullable=False)

   

    campaigns: Mapped[list["Campaign"]] = relationship(
        back_populates="owner",
        lazy='selectin'
    )
    access_tokens: Mapped[list[AccessToken]] = relationship(back_populates='user', lazy='select')


class Campaign(Base):
    __tablename__ = "campaigns"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True, nullable=False)
    owner_id: Mapped[int] = mapped_column(ForeignKey("users.id"), nullable=False)
    name: Mapped[str] = mapped_column(unique=True, nullable=True)

    start_date: Mapped[datetime] = mapped_column(nullable=False)
    end_date: Mapped[datetime] = mapped_column(nullable=False)

    owner: Mapped["User"] = relationship(
        back_populates="campaigns",
        foreign_keys=[owner_id],
        lazy="select"
    )

    channels: Mapped[list["Channel"]] = relationship(
        back_populates="campaign",
        lazy="selectin"
    )



class Channel(Base):
    __tablename__ = "channel"
    id: Mapped[int] = mapped_column(Integer,nullable=False, autoincrement=True, primary_key=True)
    name: Mapped[str] = mapped_column(String, nullable=False)
    campaign_id: Mapped[int] = mapped_column(ForeignKey("campaigns.id"))
    is_active: Mapped[bool] = mapped_column(nullable=False, default=True)
    performance: Mapped[list["PerformanceLog"]] = relationship(
        back_populates="channel", lazy='selectin'
    )
    campaign: Mapped["Campaign"] = relationship(back_populates="channels", foreign_keys=[campaign_id],lazy='selectin')


class PerformanceLog(Base):
    __tablename__ = "performance_logs"

    id: Mapped[int] = mapped_column(primary_key=True, nullable=False, autoincrement=True)
    channel_id: Mapped[str] = mapped_column(ForeignKey("channel.id"), nullable=False)
    date: Mapped[datetime] = mapped_column(DateTime, nullable=False)
    impressions: Mapped[int] = mapped_column(Integer,  nullable=False)
    clicks: Mapped[int] = mapped_column(Integer, nullable=False)
    conversions: Mapped[int] = mapped_column(Integer, nullable=False)
    cost: Mapped[int] = mapped_column(Integer, nullable=False)

    channel: Mapped["Channel"] = relationship(back_populates="performance", lazy='selectin')


class AccessToken(Base):
    __tablename__ = "access_token"

    access_token: Mapped[str] = mapped_column(primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"))
    expiration_date: Mapped[datetime] = mapped_column(DateTime, nullable=False)

    user: Mapped["User"] = relationship(back_populates='access_tokens', lazy='joined')
