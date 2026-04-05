#!/bin/bash
# Скрипт автоматической установки 3X-UI панели для VPN бота
# Запускать от root пользователя на чистом сервере (Ubuntu/Debian)

set -e

echo "🚀 Начало установки 3X-UI панели..."

# Обновление системы
echo "📦 Обновление пакетов..."
apt update && apt upgrade -y

# Установка необходимых зависимостей
echo "📦 Установка зависимостей..."
apt install -y curl wget socat unzip tar

# Установка 3X-UI панели (официальный репозиторий)
echo "🔧 Установка 3X-UI..."
bash <(curl -Ls https://raw.githubusercontent.com/vaxilu/x-ui/master/install.sh)

echo ""
echo "✅ 3X-UI панель установлена!"
echo ""
echo "📋 Важная информация:"
echo "1. Порт панели по умолчанию: 54321"
echo "2. Логин/пароль будут показаны после установки"
echo "3. Запомните эти данные для настройки бота"
echo ""
echo "🔧 Настройка бота:"
echo "1. Откройте панель: http://YOUR_SERVER_IP:54321"
echo "2. Создайте пользователя (Inbound) с протоколом VLESS или VMess"
echo "3. Включите TLS (рекомендуется с доменом)"
echo "4. Скопируйте URL API панели"
echo "5. Обновите файл .env в проекте бота:"
echo "   VPN_SERVER_URL=http://YOUR_SERVER_IP:54321"
echo "   VPN_USERNAME=your_username"
echo "   VPN_PASSWORD=your_password"
echo ""
echo "🎉 Готово! Теперь настройте бота и запустите его."
