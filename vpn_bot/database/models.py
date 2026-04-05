import asyncio
from datetime import datetime
from typing import Optional, List

from sqlalchemy import Column, Integer, String, Boolean, DateTime, BigInteger, ForeignKey
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession
from sqlalchemy.orm import declarative_base, sessionmaker, relationship

from config.settings import DATABASE_URL

Base = declarative_base()


class User(Base):
    """Модель пользователя"""
    __tablename__ = "users"
    
    id = Column(Integer, primary_key=True)
    telegram_id = Column(Integer, unique=True, nullable=False, index=True)
    username = Column(String)
    first_name = Column(String)
    created_at = Column(DateTime, default=datetime.utcnow)
    subscription_end = Column(DateTime, nullable=True)
    traffic_used = Column(BigInteger, default=0)
    traffic_limit = Column(BigInteger, default=0)
    
    keys = relationship("SubscriptionKey", back_populates="user")


class SubscriptionKey(Base):
    """Модель ключа доступа"""
    __tablename__ = "subscription_keys"
    
    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    key_uuid = Column(String, unique=True, nullable=False)
    protocol = Column(String, default="vless")  # vless, vmess, trojan
    location = Column(String, default="nl")
    created_at = Column(DateTime, default=datetime.utcnow)
    expires_at = Column(DateTime, nullable=True)
    is_active = Column(Boolean, default=True)
    
    user = relationship("User", back_populates="keys")


# Создание движка и сессии
engine = create_async_engine(DATABASE_URL, echo=False)
async_session = sessionmaker(engine, class_=AsyncSession, expire_on_commit=False)


async def init_db():
    """Инициализация базы данных"""
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)


async def get_user(telegram_id: int) -> Optional[User]:
    """Получение пользователя по Telegram ID"""
    async with async_session() as session:
        from sqlalchemy import select
        result = await session.execute(select(User).where(User.telegram_id == telegram_id))
        return result.scalar_one_or_none()


async def create_user(telegram_id: int, username: str, first_name: str) -> User:
    """Создание нового пользователя"""
    async with async_session() as session:
        user = User(
            telegram_id=telegram_id,
            username=username,
            first_name=first_name
        )
        session.add(user)
        await session.commit()
        await session.refresh(user)
        return user


async def get_or_create_user(telegram_id: int, username: str, first_name: str) -> User:
    """Получить или создать пользователя"""
    user = await get_user(telegram_id)
    if not user:
        user = await create_user(telegram_id, username, first_name)
    return user


async def create_subscription_key(user_id: int, key_uuid: str, protocol: str = "vless", 
                                   location: str = "nl", days: int = 30) -> SubscriptionKey:
    """Создание ключа подписки"""
    from datetime import timedelta
    
    async with async_session() as session:
        key = SubscriptionKey(
            user_id=user_id,
            key_uuid=key_uuid,
            protocol=protocol,
            location=location,
            expires_at=datetime.utcnow() + timedelta(days=days)
        )
        session.add(key)
        await session.commit()
        await session.refresh(key)
        return key


async def get_user_keys(user_id: int) -> List[SubscriptionKey]:
    """Получение всех ключей пользователя"""
    async with async_session() as session:
        from sqlalchemy import select
        result = await session.execute(
            select(SubscriptionKey)
            .where(SubscriptionKey.user_id == user_id)
            .where(SubscriptionKey.is_active == True)
        )
        return result.scalars().all()
