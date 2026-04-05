#!/bin/bash
# Скрипт для автозапуска VPN бота через systemd
# Устанавливает бота как сервис с автоматическим перезапуском

set -e

BOT_NAME="vpn_bot"
BOT_DIR="/root/vpn_bot"
PYTHON_VENV="$BOT_DIR/venv"

echo "🚀 Настройка автозапуска VPN бота..."

# Создание виртуального окружения
echo "📦 Создание виртуального окружения..."
cd $BOT_DIR
python3 -m venv venv
source $PYTHON_VENV/bin/activate
pip install --upgrade pip
pip install -r requirements.txt

# Создание systemd сервиса
echo "🔧 Создание systemd сервиса..."
cat > /etc/systemd/system/$BOT_NAME.service << EOF
[Unit]
Description=VPN Telegram Bot
After=network.target

[Service]
Type=simple
User=root
WorkingDirectory=$BOT_DIR
Environment="PATH=$PYTHON_VENV/bin"
ExecStart=$PYTHON_VENV/bin/python main.py
Restart=always
RestartSec=10
StandardOutput=journal
StandardError=journal
SyslogIdentifier=$BOT_NAME

[Install]
WantedBy=multi-user.target
EOF

# Перезагрузка systemd и запуск сервиса
echo "▶️ Запуск сервиса..."
systemctl daemon-reload
systemctl enable $BOT_NAME
systemctl start $BOT_NAME

echo ""
echo "✅ Бот настроен как сервис!"
echo ""
echo "📋 Управление сервисом:"
echo "  systemctl status $BOT_NAME    - Проверка статуса"
echo "  systemctl stop $BOT_NAME      - Остановка"
echo "  systemctl restart $BOT_NAME   - Перезапуск"
echo "  journalctl -u $BOT_NAME -f    - Просмотр логов"
echo ""
echo "🎉 Бот запущен и будет автоматически перезапускаться при ошибках!"
