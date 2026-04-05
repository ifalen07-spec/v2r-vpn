from aiogram import Router, F
from aiogram.types import CallbackQuery
from aiogram.utils.keyboard import InlineKeyboardBuilder

router = Router()


@router.callback_query(F.data == "keys")
async def callback_keys(callback: CallbackQuery):
    """Управление ключами доступа"""
    
    builder = InlineKeyboardBuilder()
    builder.button(text="🔑 Создать новый ключ", callback_data="create_key")
    builder.button(text="📋 Мои ключи", callback_data="my_keys")
    builder.button(text="📖 Как использовать", callback_data="key_instruction")
    builder.button(text="⬅️ Назад", callback_data="back_menu")
    builder.adjust(1, 2)
    
    keys_text = (
        "🔑 **Ключи доступа**\n\n"
        "Здесь вы можете управлять своими ключами для подключения к VPN.\n\n"
        "Ключи поддерживают протоколы:\n"
        "• VLESS - современный и быстрый\n"
        "• VMess - проверенный временем\n"
        "• Trojan - маскируется под HTTPS\n\n"
        "Выберите действие:"
    )
    
    await callback.message.edit_text(
        text=keys_text,
        reply_markup=builder.as_markup(),
        parse_mode="Markdown"
    )


@router.callback_query(F.data == "create_key")
async def callback_create_key(callback: CallbackQuery):
    """Создание нового ключа"""
    
    # В реальном проекте здесь будет вызов API VPN сервера
    demo_key = "vless://uuid@server.com:443?encryption=none&security=tls&type=ws&path=%2F#vpn-key"
    
    builder = InlineKeyboardBuilder()
    builder.button(text="📋 Скопировать", callback_data="copy_key")
    builder.button(text="🔄 Обновить", callback_data="create_key")
    builder.button(text="⬅️ Назад", callback_data="keys")
    builder.adjust(2, 1)
    
    key_text = (
        "✅ **Ключ создан успешно!**\n\n"
        "Ваш ключ доступа:\n"
        f"`{demo_key}`\n\n"
        "**Как использовать:**\n"
        "1. Скопируйте ключ\n"
        "2. Установите приложение (Hiddify, V2Ray, Streisand)\n"
        "3. Импортируйте ключ в приложении\n"
        "4. Подключитесь!\n\n"
        "Приложения для подключения:\n"
        "• iOS: V2Box, Shadowrocket\n"
        "• Android: v2rayNG, Hiddify\n"
        "• Windows: Hiddify, Nekoray\n"
        "• macOS: V2Box, Hiddify"
    )
    
    await callback.message.edit_text(
        text=key_text,
        reply_markup=builder.as_markup(),
        parse_mode="Markdown"
    )


@router.callback_query(F.data == "my_keys")
async def callback_my_keys(callback: CallbackQuery):
    """Список моих ключей"""
    
    builder = InlineKeyboardBuilder()
    builder.button(text="➕ Создать новый", callback_data="create_key")
    builder.button(text="⬅️ Назад", callback_data="keys")
    builder.adjust(1)
    
    my_keys_text = (
        "📋 **Ваши ключи доступа**\n\n"
        "У вас пока нет активных ключей.\n"
        "Нажмите 'Создать новый', чтобы получить ключ доступа.\n\n"
        "_Ключи хранятся 30 дней после создания._"
    )
    
    await callback.message.edit_text(
        text=my_keys_text,
        reply_markup=builder.as_markup(),
        parse_mode="Markdown"
    )


@router.callback_query(F.data == "key_instruction")
async def callback_key_instruction(callback: CallbackQuery):
    """Инструкция по использованию ключей"""
    
    builder = InlineKeyboardBuilder()
    builder.button(text="⬅️ Назад", callback_data="keys")
    builder.adjust(1)
    
    instruction_text = (
        "📖 **Инструкция по подключению**\n\n"
        "**Шаг 1: Установка приложения**\n"
        "Скачайте одно из приложений:\n"
        "• Hiddify (все платформы) - рекомендуется\n"
        "• v2rayNG (Android)\n"
        "• V2Box (iOS)\n"
        "• Nekoray (Windows/Linux)\n\n"
        "**Шаг 2: Импорт ключа**\n"
        "1. Скопируйте ключ из бота\n"
        "2. Откройте приложение\n"
        "3. Нажмите '+' или 'Import'\n"
        "4. Вставьте ключ\n\n"
        "**Шаг 3: Подключение**\n"
        "1. Выберите сервер в списке\n"
        "2. Нажмите кнопку подключения\n"
        "3. Готово! VPN активен 🎉\n\n"
        "**Проверка:**\n"
        "Откройте сайт 2ip.ru - должен измениться IP адрес."
    )
    
    await callback.message.edit_text(
        text=instruction_text,
        reply_markup=builder.as_markup(),
        parse_mode="Markdown"
    )


@router.callback_query(F.data == "locations")
async def callback_locations(callback: CallbackQuery):
    """Выбор локации"""
    
    from config.settings import SERVER_LOCATIONS
    
    builder = InlineKeyboardBuilder()
    
    for location in SERVER_LOCATIONS:
        builder.button(
            text=location["name"],
            callback_data=f"location_{location['id']}"
        )
    
    builder.button(text="⬅️ Назад", callback_data="back_menu")
    builder.adjust(1)
    
    locations_text = (
        "🌍 **Выбор локации сервера**\n\n"
        "Доступные серверы:\n\n"
    )
    
    for location in SERVER_LOCATIONS:
        locations_text += f"• {location['name']}\n"
    
    locations_text += "\nВыберите страну для подключения."
    
    await callback.message.edit_text(
        text=locations_text,
        reply_markup=builder.as_markup(),
        parse_mode="Markdown"
    )


@router.callback_query(F.data.startswith("location_"))
async def callback_location_select(callback: CallbackQuery):
    """Выбор конкретной локации"""
    
    location_id = callback.data.split("_")[1]
    
    from config.settings import SERVER_LOCATIONS
    location = next((l for l in SERVER_LOCATIONS if l["id"] == location_id), None)
    
    if not location:
        await callback.answer("Локация не найдена", show_alert=True)
        return
    
    builder = InlineKeyboardBuilder()
    builder.button(text="✅ Выбрать", callback_data=f"select_location_{location_id}")
    builder.button(text="⬅️ Назад", callback_data="locations")
    builder.adjust(1)
    
    location_text = (
        f"🌍 **{location['name']}**\n\n"
        f"Сервер: {location['host']}\n"
        "Статус: 🟢 Онлайн\n"
        "Пинг: ~50ms\n"
        "Загрузка: 45%\n\n"
        "Хотите подключить эту локацию?"
    )
    
    await callback.message.edit_text(
        text=location_text,
        reply_markup=builder.as_markup(),
        parse_mode="Markdown"
    )


@router.callback_query(F.data == "stats")
async def callback_stats(callback: CallbackQuery):
    """Статистика использования"""
    
    builder = InlineKeyboardBuilder()
    builder.button(text="🔄 Обновить", callback_data="stats")
    builder.button(text="⬅️ Назад", callback_data="back_menu")
    builder.adjust(1)
    
    stats_text = (
        "📊 **Ваша статистика**\n\n"
        "📈 Трафик:\n"
        "• Использовано: 0 GB\n"
        "• Доступно: 100 GB\n"
        "• Осталось дней: 30\n\n"
        "📱 Устройства: 0\n"
        "🔑 Активных ключей: 0\n\n"
        "💳 Подписка: Неактивна\n"
        "Срок действия: —\n\n"
        "_Статистика обновляется раз в час._"
    )
    
    await callback.message.edit_text(
        text=stats_text,
        reply_markup=builder.as_markup(),
        parse_mode="Markdown"
    )
