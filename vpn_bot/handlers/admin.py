from aiogram import Router, F
from aiogram.types import CallbackQuery, Message
from aiogram.utils.keyboard import InlineKeyboardBuilder
from aiogram.filters import Command

router = Router()

# Список пользователей с доступом к админке (добавьте свой Telegram ID)
ADMIN_IDS = [123456789]  # Замените на ваш Telegram ID


@router.message(Command("admin"))
async def cmd_admin(message: Message):
    """Команда /admin для входа в админ-панель"""
    if message.from_user.id not in ADMIN_IDS:
        await message.answer("❌ У вас нет доступа к админ-панели.")
        return
    
    builder = InlineKeyboardBuilder()
    builder.button(text="👥 Пользователи", callback_data="admin_users")
    builder.button(text="📊 Статистика", callback_data="admin_stats")
    builder.button(text="🔑 Ключи", callback_data="admin_keys")
    builder.button(text="💰 Платежи", callback_data="admin_payments")
    builder.button(text="⚙️ Настройки", callback_data="admin_settings")
    builder.adjust(1)
    
    await message.answer(
        "🛡 **Админ-панель**\n\n"
        "Выберите раздел для управления:",
        reply_markup=builder.as_markup(),
        parse_mode="Markdown"
    )


@router.callback_query(F.data == "admin_users")
async def callback_admin_users(callback: CallbackQuery):
    """Управление пользователями"""
    # Здесь будет логика получения списка пользователей из БД
    users_text = (
        "👥 **Пользователи**\n\n"
        "Всего пользователей: 0\n"
        "Активных подписок: 0\n\n"
        "_Функционал в разработке..._"
    )
    
    builder = InlineKeyboardBuilder()
    builder.button(text="🔍 Поиск пользователя", callback_data="admin_search_user")
    builder.button(text="📤 Рассылка", callback_data="admin_broadcast")
    builder.button(text="⬅️ Назад", callback_data="admin_menu")
    builder.adjust(1)
    
    await callback.message.edit_text(
        text=users_text,
        reply_markup=builder.as_markup(),
        parse_mode="Markdown"
    )


@router.callback_query(F.data == "admin_stats")
async def callback_admin_stats(callback: CallbackQuery):
    """Статистика бота"""
    stats_text = (
        "📊 **Статистика бота**\n\n"
        "👥 Пользователей: 0\n"
        "✅ Активных подписок: 0\n"
        "🔑 Выдано ключей: 0\n"
        "💰 Доход за сегодня: 0₽\n"
        "💰 Доход за месяц: 0₽\n\n"
        "_Функционал в разработке..._"
    )
    
    builder = InlineKeyboardBuilder()
    builder.button(text="🔄 Обновить", callback_data="admin_stats")
    builder.button(text="⬅️ Назад", callback_data="admin_menu")
    builder.adjust(1)
    
    await callback.message.edit_text(
        text=stats_text,
        reply_markup=builder.as_markup(),
        parse_mode="Markdown"
    )


@router.callback_query(F.data == "admin_keys")
async def callback_admin_keys(callback: CallbackQuery):
    """Управление ключами"""
    keys_text = (
        "🔑 **Управление ключами**\n\n"
        "Доступные действия:\n"
        "• Просмотр всех ключей\n"
        "• Блокировка ключа\n"
        "• Продление подписки\n"
        "• Генерация тестового ключа\n\n"
        "_Функционал в разработке..._"
    )
    
    builder = InlineKeyboardBuilder()
    builder.button(text="➕ Создать ключ", callback_data="admin_create_key")
    builder.button(text="🗑 Удалить ключ", callback_data="admin_delete_key")
    builder.button(text="⬅️ Назад", callback_data="admin_menu")
    builder.adjust(1)
    
    await callback.message.edit_text(
        text=keys_text,
        reply_markup=builder.as_markup(),
        parse_mode="Markdown"
    )


@router.callback_query(F.data == "admin_payments")
async def callback_admin_payments(callback: CallbackQuery):
    """Управление платежами"""
    payments_text = (
        "💰 **Платежи**\n\n"
        "Последние платежи:\n"
        "Нет платежей\n\n"
        "Настройки платежной системы:\n"
        "• Система: ЮKassa\n"
        "• Статус: ✅ Активна\n\n"
        "_Функционал в разработке..._"
    )
    
    builder = InlineKeyboardBuilder()
    builder.button(text="📄 История платежей", callback_data="admin_payment_history")
    builder.button(text="⚙️ Настройка оплаты", callback_data="admin_payment_settings")
    builder.button(text="⬅️ Назад", callback_data="admin_menu")
    builder.adjust(1)
    
    await callback.message.edit_text(
        text=payments_text,
        reply_markup=builder.as_markup(),
        parse_mode="Markdown"
    )


@router.callback_query(F.data == "admin_settings")
async def callback_admin_settings(callback: CallbackQuery):
    """Настройки бота"""
    settings_text = (
        "⚙️ **Настройки бота**\n\n"
        "Текущие настройки:\n"
        "• VPN сервер: localhost:54321\n"
        "• Платежная система: ЮKassa\n"
        "• Тестовый режим: ❌ Выключен\n\n"
        "_Функционал в разработке..._"
    )
    
    builder = InlineKeyboardBuilder()
    builder.button(text="🔧 Изменить настройки", callback_data="admin_edit_settings")
    builder.button(text="📝 Редактировать текст", callback_data="admin_edit_texts")
    builder.button(text="⬅️ Назад", callback_data="admin_menu")
    builder.adjust(1)
    
    await callback.message.edit_text(
        text=settings_text,
        reply_markup=builder.as_markup(),
        parse_mode="Markdown"
    )


@router.callback_query(F.data == "admin_menu")
async def callback_admin_menu(callback: CallbackQuery):
    """Возврат в главное меню админки"""
    builder = InlineKeyboardBuilder()
    builder.button(text="👥 Пользователи", callback_data="admin_users")
    builder.button(text="📊 Статистика", callback_data="admin_stats")
    builder.button(text="🔑 Ключи", callback_data="admin_keys")
    builder.button(text="💰 Платежи", callback_data="admin_payments")
    builder.button(text="⚙️ Настройки", callback_data="admin_settings")
    builder.adjust(1)
    
    await callback.message.edit_text(
        text="🛡 **Админ-панель**\n\nВыберите раздел для управления:",
        reply_markup=builder.as_markup(),
        parse_mode="Markdown"
    )


@router.callback_query(F.data == "admin_search_user")
async def callback_admin_search_user(callback: CallbackQuery):
    """Поиск пользователя"""
    await callback.answer("Введите username или ID пользователя для поиска", show_alert=True)


@router.callback_query(F.data == "admin_broadcast")
async def callback_admin_broadcast(callback: CallbackQuery):
    """Рассылка сообщений"""
    broadcast_text = (
        "📤 **Рассылка сообщений**\n\n"
        "Отправьте сообщение, которое нужно разослать всем пользователям.\n"
        "Для отмены напишите /cancel"
    )
    
    builder = InlineKeyboardBuilder()
    builder.button(text="❌ Отмена", callback_data="admin_menu")
    builder.adjust(1)
    
    await callback.message.edit_text(
        text=broadcast_text,
        reply_markup=builder.as_markup(),
        parse_mode="Markdown"
    )


@router.callback_query(F.data == "admin_create_key")
async def callback_admin_create_key(callback: CallbackQuery):
    """Создание ключа"""
    await callback.answer("Выберите пользователя для создания ключа", show_alert=True)


@router.callback_query(F.data == "admin_delete_key")
async def callback_admin_delete_key(callback: CallbackQuery):
    """Удаление ключа"""
    await callback.answer("Введите ключ для удаления", show_alert=True)


@router.callback_query(F.data == "admin_payment_history")
async def callback_admin_payment_history(callback: CallbackQuery):
    """История платежей"""
    await callback.answer("История платежей пуста", show_alert=True)


@router.callback_query(F.data == "admin_payment_settings")
async def callback_admin_payment_settings(callback: CallbackQuery):
    """Настройки платежей"""
    await callback.answer("Настройки платежной системы", show_alert=True)


@router.callback_query(F.data == "admin_edit_settings")
async def callback_admin_edit_settings(callback: CallbackQuery):
    """Редактирование настроек"""
    await callback.answer("Изменение настроек бота", show_alert=True)


@router.callback_query(F.data == "admin_edit_texts")
async def callback_admin_edit_texts(callback: CallbackQuery):
    """Редактирование текстов"""
    await callback.answer("Изменение текстов сообщений", show_alert=True)
