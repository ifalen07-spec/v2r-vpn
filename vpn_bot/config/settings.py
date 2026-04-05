import os
from dotenv import load_dotenv

load_dotenv()

# Токен бота от @BotFather
BOT_TOKEN = os.getenv("BOT_TOKEN", "")

# URL базы данных (по умолчанию SQLite)
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite+aiosqlite:///vpn_bot.db")

# URL вашего VPN сервера (3X-UI, Marzban и т.д.)
VPN_SERVER_URL = os.getenv("VPN_SERVER_URL", "http://localhost:54321")

# Логин и пароль от панели управления VPN
VPN_USERNAME = os.getenv("VPN_USERNAME", "admin")
VPN_PASSWORD = os.getenv("VPN_PASSWORD", "admin")

# ID администратора для уведомлений
ADMIN_ID = int(os.getenv("ADMIN_ID", "0"))

# Платежная система (yookassa, cryptobot, telegram_stars)
PAYMENT_SYSTEM = os.getenv("PAYMENT_SYSTEM", "yookassa")
YOOKASSA_SHOP_ID = os.getenv("YOOKASSA_SHOP_ID", "")
YOOKASSA_SECRET_KEY = os.getenv("YOOKASSA_SECRET_KEY", "")
CRYPTOBOT_TOKEN = os.getenv("CRYPTOBOT_TOKEN", "")

# Ссылки на каналы (как в OpenGate)
CHANNELS = {
    "community": "opengate_community",  # Ваш канал
    "faq": "opengate_faq",              # Канал с FAQ
    "support": "opengatevpn_support"    # Поддержка
}

# Тарифные планы
SUBSCRIPTION_PLANS = {
    "1_month": {
        "name": "1 месяц",
        "price": 99,
        "duration_days": 30,
        "traffic_gb": 100
    },
    "3_months": {
        "name": "3 месяца",
        "price": 249,
        "duration_days": 90,
        "traffic_gb": 300
    },
    "6_months": {
        "name": "6 месяцев",
        "price": 449,
        "duration_days": 180,
        "traffic_gb": 600
    },
    "12_months": {
        "name": "12 месяцев",
        "price": 799,
        "duration_days": 365,
        "traffic_gb": 1500
    }
}

# Локации серверов
SERVER_LOCATIONS = [
    {"id": "nl", "name": "🇳🇱 Нидерланды", "host": "nl.vpn.example.com"},
    {"id": "de", "name": "🇩🇪 Германия", "host": "de.vpn.example.com"},
    {"id": "us", "name": "🇺🇸 США", "host": "us.vpn.example.com"},
    {"id": "sg", "name": "🇸🇬 Сингапур", "host": "sg.vpn.example.com"},
]
