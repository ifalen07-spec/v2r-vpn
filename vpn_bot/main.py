import asyncio
import logging
from aiogram import Bot, Dispatcher
from aiogram.enums import ParseMode
from aiogram.client.default import DefaultBotProperties

from config.settings import BOT_TOKEN
from database.models import init_db, get_or_create_user
from handlers.start import router as start_router
from handlers.subscription import router as subscription_router
from handlers.keys import router as keys_router
from handlers.admin import router as admin_router

# Настройка логирования
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s"
)
logger = logging.getLogger(__name__)


async def main():
    """Основная функция запуска бота"""
    
    # Инициализация бота
    bot = Bot(
        token=BOT_TOKEN,
        default=DefaultBotProperties(parse_mode=ParseMode.HTML)
    )
    
    # Инициализация диспетчера
    dp = Dispatcher()
    
    # Регистрация роутеров
    dp.include_router(start_router)
    dp.include_router(subscription_router)
    dp.include_router(keys_router)
    dp.include_router(admin_router)
    
    # Инициализация базы данных
    await init_db()
    logger.info("База данных инициализирована")
    
    # Middleware для регистрации пользователей
    @dp.middleware()
    async def user_middleware(handler, event, data):
        from aiogram.types import Message, CallbackQuery
        
        user = None
        if isinstance(event, Message):
            user = event.from_user
        elif isinstance(event, CallbackQuery):
            user = event.from_user
        
        if user:
            await get_or_create_user(
                telegram_id=user.id,
                username=user.username or "",
                first_name=user.first_name or ""
            )
        
        return await handler(event, data)
    
    logger.info("Бот запущен...")
    
    # Запуск polling
    await dp.start_polling(bot)


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("Бот остановлен")
