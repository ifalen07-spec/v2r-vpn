# Полное руководство по запуску VPN бота

## 📋 Содержание
1. [Создание бота в Telegram](#1-создание-бота-в-telegram)
2. [Настройка проекта](#2-настройка-проекта)
3. [Установка VPN сервера (3X-UI)](#3-установка-vpn-сервера-3x-ui)
4. [Настройка платежной системы](#4-настройка-платежной-системы)
5. [Запуск бота](#5-запуск-бота)
6. [Автозапуск на сервере](#6-автозапуск-на-сервере)
7. [Админ-панель](#7-админ-панель)

---

## 1. Создание бота в Telegram

### Шаг 1: Создайте бота через @BotFather
1. Откройте Telegram и найдите [@BotFather](https://t.me/BotFather)
2. Отправьте команду `/newbot`
3. Введите имя бота (например: `OpenGate VPN`)
4. Введите username бота (должен заканчиваться на `bot`, например: `my_openvpn_bot`)
5. **Сохраните полученный токен** (выглядит как: `8720269784:AAGtjosn3zoM5NM3hOkCV4bociRGh1ug7ew`)

### Шаг 2: Настройте бота
1. Отправьте @BotFather команду `/setcommands`
2. Выберите вашего бота
3. Введите команды:
```
start - Запустить бота
admin - Админ-панель (только для владельца)
help - Помощь
```

### Шаг 3: Узнайте свой Telegram ID
1. Найдите бота [@userinfobot](https://t.me/userinfobot)
2. Нажмите Start
3. Скопируйте ваш ID (число, например: `123456789`)

---

## 2. Настройка проекта

### Шаг 1: Скопируйте файл настроек
```bash
cd /workspace/vpn_bot
cp .env.example .env
```

### Шаг 2: Отредактируйте `.env`
Откройте файл `.env` и заполните значения:

```env
# Токен от @BotFather
BOT_TOKEN=8720269784:AAGtjosn3zoM5NM3hOkCV4bociRGh1ug7ew

# Ваш Telegram ID (для админ-панели)
ADMIN_ID=123456789

# Настройки VPN сервера (заполняется после установки 3X-UI)
VPN_SERVER_URL=http://YOUR_SERVER_IP:54321
VPN_USERNAME=admin
VPN_PASSWORD=your_password

# Платежная система (yookassa, cryptobot, telegram_stars)
PAYMENT_SYSTEM=yookassa
YOOKASSA_SHOP_ID=ваш_shop_id
YOOKASSA_SECRET_KEY=ваш_secret_key
```

### Шаг 3: Установите зависимости
```bash
pip install -r requirements.txt
```

---

## 3. Установка VPN сервера (3X-UI)

### Требования:
- Сервер с Ubuntu 20.04+ или Debian 10+
- Минимум 512 MB RAM
- Открытые порты: 54321 (панель), 443/80 (для HTTPS)

### Автоматическая установка:
```bash
# Сделайте скрипт исполняемым
chmod +x scripts/install_3xui.sh

# Запустите установку (от root!)
sudo ./scripts/install_3xui.sh
```

### Ручная установка:
```bash
# Обновите систему
apt update && apt upgrade -y

# Установите 3X-UI
bash <(curl -Ls https://raw.githubusercontent.com/vaxilu/x-ui/master/install.sh)
```

### После установки:
1. Откройте панель: `http://YOUR_SERVER_IP:54321`
2. Войдите с логином/паролем (показаны после установки)
3. Перейдите в **Inbounds** → **Add Inbound**
4. Выберите протокол: **VLESS** или **VMess**
5. Настройте:
   - Port: 443 (рекомендуется)
   - TLS: включите (нужен домен)
   - Path: `/vless` или любой другой
6. Сохраните и скопируйте ссылку для подключения

### Обновите `.env`:
```env
VPN_SERVER_URL=http://YOUR_SERVER_IP:54321
VPN_USERNAME=ваш_логин
VPN_PASSWORD=ваш_пароль
```

---

## 4. Настройка платежной системы

### Вариант 1: ЮKassa (рекомендуется для РФ)
1. Зарегистрируйтесь на [yookassa.ru](https://yookassa.ru/)
2. Пройдите верификацию
3. Создайте магазин в личном кабинете
4. Получите `shopId` и `secretKey`
5. Добавьте в `.env`:
```env
PAYMENT_SYSTEM=yookassa
YOOKASSA_SHOP_ID=ваш_shop_id
YOOKASSA_SECRET_KEY=ваш_secret_key
```

### Вариант 2: CryptoBot (криптовалюта)
1. Откройте [@CryptoBot](https://t.me/CryptoBot)
2. Создайте кошелек
3. Получите API токен в настройках
4. Добавьте в `.env`:
```env
PAYMENT_SYSTEM=cryptobot
CRYPTOBOT_TOKEN=ваш_token
```

### Вариант 3: Telegram Stars
1. Откройте [@PremiumBot](https://t.me/PremiumBot)
2. Купите Stars
3. В коде бота уже настроена поддержка Stars

---

## 5. Запуск бота

### Тестовый запуск:
```bash
cd /workspace/vpn_bot
python main.py
```

### Проверка работы:
1. Найдите вашего бота в Telegram по username
2. Нажмите `/start`
3. Проверьте все кнопки меню

---

## 6. Автозапуск на сервере

### Автоматическая настройка:
```bash
# Сделайте скрипт исполняемым
chmod +x scripts/setup_autostart.sh

# Запустите настройку (от root!)
sudo ./scripts/setup_autostart.sh
```

### Ручная настройка systemd:
```bash
# Создайте сервис
sudo nano /etc/systemd/system/vpn_bot.service
```

Вставьте содержимое:
```ini
[Unit]
Description=VPN Telegram Bot
After=network.target

[Service]
Type=simple
User=root
WorkingDirectory=/root/vpn_bot
Environment="PATH=/root/vpn_bot/venv/bin"
ExecStart=/root/vpn_bot/venv/bin/python main.py
Restart=always
RestartSec=10

[Install]
WantedBy=multi-user.target
```

### Управление сервисом:
```bash
# Запуск
sudo systemctl start vpn_bot

# Автозагрузка при старте
sudo systemctl enable vpn_bot

# Проверка статуса
sudo systemctl status vpn_bot

# Просмотр логов
sudo journalctl -u vpn_bot -f

# Перезапуск
sudo systemctl restart vpn_bot
```

---

## 7. Админ-панель

### Доступ к админ-панели:
1. Отправьте боту команду `/admin`
2. Если ваш ID указан в `ADMIN_ID`, откроется меню

### Функции админ-панели:
- 👥 **Пользователи**: просмотр, поиск, рассылки
- 📊 **Статистика**: пользователи, подписки, доход
- 🔑 **Ключи**: управление VPN ключами
- 💰 **Платежи**: история платежей, настройки
- ⚙️ **Настройки**: конфигурация бота

---

## 🎯 Структура проекта

```
vpn_bot/
├── main.py                 # Точка входа
├── config/
│   └── settings.py         # Настройки из .env
├── database/
│   └── models.py           # Модели базы данных
├── handlers/
│   ├── start.py            # Обработчик /start
│   ├── subscription.py     # Подписки и оплата
│   ├── keys.py             # Управление ключами
│   └── admin.py            # Админ-панель
├── utils/
│   └── vpn_manager.py      # Работа с VPN сервером
├── scripts/
│   ├── install_3xui.sh     # Установка 3X-UI
│   └── setup_autostart.sh  # Настройка автозапуска
├── .env                    # Конфигурация (не коммитить!)
├── .env.example            # Пример конфигурации
├── requirements.txt        # Зависимости Python
└── README.md               # Этот файл
```

---

## 🔒 Безопасность

1. **Никогда не коммитьте `.env`** в git
2. Используйте HTTPS для VPN сервера
3. Регулярно обновляйте сервер и зависимости
4. Ограничьте доступ к админ-панели по IP

---

## 🆘 Troubleshooting

### Бот не запускается:
```bash
# Проверьте логи
python main.py 2>&1 | tee bot.log

# Проверьте токен
echo $BOT_TOKEN
```

### Ошибка подключения к VPN серверу:
1. Проверьте, работает ли 3X-UI панель
2. Убедитесь, что порт открыт в фаерволе
3. Проверьте логин/пароль в `.env`

### Платежи не работают:
1. Проверьте API ключи платежной системы
2. Убедитесь, что магазин активирован
3. Проверьте вебхуки (если требуются)

---

## 📞 Поддержка

Если возникли проблемы:
1. Проверьте логи бота
2. Убедитесь, что все зависимости установлены
3. Проверьте настройки в `.env`

---

## 🎉 Готово!

Ваш VPN бот готов к работе! Теперь вы можете:
- Рекламировать бота в каналах
- Принимать платежи
- Выдавать ключи доступа
- Управлять пользователями через админ-панель

**Ссылка на бота:** `https://t.me/YOUR_BOT_USERNAME`
