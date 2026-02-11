from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship
from sqlalchemy import (
  Integer,
  String,
  ForeignKey,
  DateTime
  
)
from datetime import datetime

from secrets_1 import generate_token, get_expiration_date

class Base(DeclarativeBase):
  pass


class User(Base):
  __tablename__ = 'users'

  id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)

  email: Mapped[str] = mapped_column(
    String(1024),
    index=True,
    unique=True,
    nullable=False
  )
  hashed_password: Mapped[str] = mapped_column(String(1024), nullable=False)


class AccessToken(Base):
  __tablename__ = 'access_tokens'

  access_token: Mapped[str] = mapped_column(String(1024), primary_key=True, default=generate_token)
  user_id: Mapped[int] = mapped_column(ForeignKey('users.id'), nullable=False)
  expiration_date: Mapped[datetime] = mapped_column(DateTime, nullable=False, default=get_expiration_date)
  user: Mapped[User] = relationship("User", lazy= 'joined')
