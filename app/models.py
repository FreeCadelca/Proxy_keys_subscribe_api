from sqlalchemy.orm import DeclarativeBase
from sqlalchemy.orm import relationship
from datetime import datetime, timezone
from sqlalchemy import *

class Base(DeclarativeBase):
    pass

class User(Base):
    """Модель пользователя."""
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    telegram_id = Column(Integer, unique=True, index=True, nullable=False)
    username = Column(String, nullable=True)
    nickname = Column(String, unique=True, index=True, nullable=True)  # Ник от админа, unique
    balance = Column(Integer, default=0)
    registered_at = Column(DateTime, default=datetime.now(timezone.utc))
    keys = relationship("Key", back_populates="user")
    sub_tokens = relationship("SubToken", back_populates="user")

class SubToken(Base):
    """Модель токенов подписки"""
    __tablename__ = "sub_tokens"
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    token_text = Column(Text, nullable=False)
    user = relationship("User", back_populates="sub_tokens")

class Key(Base):
    """Модель ключей"""
    __tablename__ = "keys"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    key_text = Column(Text, nullable=False)
    added_at = Column(DateTime, default=datetime.now(timezone.utc))
    tag = Column(Text, nullable=True)

    user = relationship("User", back_populates="keys")