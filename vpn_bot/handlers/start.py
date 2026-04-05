from aiogram import Router, F
from aiogram.types import Message, CallbackQuery
from aiogram.filters import CommandStart
from aiogram.utils.keyboard import InlineKeyboardBuilder

router = Router()


@router.message(CommandStart())
async def cmd_start(message: Message):
    """Обработчик команды /start"""
    
    builder = InlineKeyboardBuilder()
    
    # Кнопка подключения (главная)
    builder.button(text="🚀 Подключиться", callback_data="connect")
    
    # Кнопки меню
    builder.button(text="💳 Моя подписка", callback_data="subscription")
    builder.button(text="🔑 Ключи доступа", callback_data="keys")
    builder.button(text="🌍 Локации", callback_data="locations")
    builder.button(text="📊 Статистика", callback_data="stats")
    builder.button(text="❓ FAQ", callback_data="faq")
    builder.button(text="💬 Поддержка", callback_data="support")
    
    # Настройки клавиатуры
    builder.adjust(1, 2, 2)
    
    welcome_text = (
        "👋 **Добро пожаловать в VPN сервис!**\n\n"
        "Здесь вы можете:\n"
        "• 🚀 Быстро подключиться к VPN\n"
        "• 💳 Управлять подпиской\n"
        "• 🔑 Получать ключи доступа\n"
        "• 🌍 Выбирать локации серверов\n"
        "• 📊 Смотреть статистику использования\n\n"
        "Нажмите **🚀 Подключиться**, чтобы начать!"
    )
    
    await message.answer(
        text=welcome_text,
        reply_markup=builder.as_markup(),
        parse_mode="Markdown"
    )


@router.callback_query(F.data == "connect")
async def callback_connect(callback: CallbackQuery):
    """Кнопка подключения"""
    
    builder = InlineKeyboardBuilder()
    builder.button(text="📥 Получить ключ", callback_data="get_key")
    builder.button(text="📖 Инструкция", callback_data="instruction")
    builder.button(text="⬅️ Назад", callback_data="back_menu")
    builder.adjust(1, 2)
    
    connect_text = (
        "🔐 **Подключение к VPN**\n\n"
        "Для подключения вам понадобится ключ доступа.\n"
        "Мы поддерживаем протоколы:\n"
        "• VLESS\n"
        "• VMess\n"
        "• Trojan\n\n"
        "Выберите действие:"
    )
    
    await callback.message.edit_text(
        text=connect_text,
        reply_markup=builder.as_markup(),
        parse_mode="Markdown"
    )


@router.callback_query(F.data == "back_menu")
async def callback_back_menu(callback: CallbackQuery):
    """Возврат в главное меню"""
    await cmd_start(callback.message)


@router.callback_query(F.data == "faq")
async def callback_faq(callback: CallbackQuery):
    """FAQ - часто задаваемые вопросы"""
    
    faq_text = (
        "❓ **Часто задаваемые вопросы**\n\n"
        "**Q: Как подключить VPN?**\n"
        "A: Нажмите 'Подключиться' → 'Получить ключ' → следуйте инструкции.\n\n"
        "**Q: Какие устройства поддерживаются?**\n"
        "A: iOS, Android, Windows, macOS, Linux.\n\n"
        "**Q: Можно ли использовать на нескольких устройствах?**\n"
        "A: Да, один ключ работает на всех ваших устройствах.\n\n"
        "**Q: Как продлить подписку?**\n"
        "A: Перейдите в раздел 'Моя подписка' и выберите тариф.\n\n"
        "Больше вопросов в нашем канале: @opengate_faq"
    )
    
    builder = InlineKeyboardBuilder()
    builder.button(text="⬅️ Назад", callback_data="back_menu")
    
    await callback.message.edit_text(
        text=faq_text,
        reply_markup=builder.as_markup(),
        parse_mode="Markdown"
    )


@router.callback_query(F.data == "support")
async def callback_support(callback: CallbackQuery):
    """Поддержка"""
    
    support_text = (
        "💬 **Техническая поддержка**\n\n"
        "Если у вас возникли проблемы или вопросы:\n"
        "• Напишите нам: @opengatevpn_support\n"
        "• Посетите канал: @opengate_community\n\n"
        "Мы отвечаем в течение 15 минут!"
    )
    
    builder = InlineKeyboardBuilder()
    builder.button(text="✉️ Написать в поддержку", url="https://t.me/opengatevpn_support")
    builder.button(text="📢 Наш канал", url="https://t.me/opengate_community")
    builder.button(text="⬅️ Назад", callback_data="back_menu")
    builder.adjust(1, 2)
    
    await callback.message.edit_text(
        text=support_text,
        reply_markup=builder.as_markup(),
        parse_mode="Markdown"
    )
