from aiogram import Router, F
from aiogram.types import CallbackQuery, LabeledPrice, PreCheckoutQuery
from aiogram.utils.keyboard import InlineKeyboardBuilder
from config.settings import SUBSCRIPTION_PLANS, PAYMENT_SYSTEM, YOOKASSA_SHOP_ID, CRYPTOBOT_TOKEN

router = Router()


@router.callback_query(F.data == "subscription")
async def callback_subscription(callback: CallbackQuery):
    """Управление подпиской"""
    
    builder = InlineKeyboardBuilder()
    
    # Кнопки тарифов
    for plan_id, plan in SUBSCRIPTION_PLANS.items():
        builder.button(
            text=f"{plan['name']} - {plan['price']}₽ ({plan['traffic_gb']}GB)",
            callback_data=f"plan_{plan_id}"
        )
    
    builder.button(text="⬅️ Назад", callback_data="back_menu")
    builder.adjust(1)
    
    subscription_text = (
        "💳 **Управление подпиской**\n\n"
        "Выберите тарифный план:\n\n"
    )
    
    for plan in SUBSCRIPTION_PLANS.values():
        subscription_text += f"• {plan['name']}: {plan['price']}₽ ({plan['traffic_gb']}GB трафика)\n"
    
    subscription_text += "\nВсе тарифы включают:\n"
    subscription_text += "• Безлимитная скорость\n"
    subscription_text += "• Поддержка всех устройств\n"
    subscription_text += "• Автоматическое продление"
    
    await callback.message.edit_text(
        text=subscription_text,
        reply_markup=builder.as_markup(),
        parse_mode="Markdown"
    )


@router.callback_query(F.data.startswith("plan_"))
async def callback_plan_select(callback: CallbackQuery):
    """Выбор тарифа"""
    
    plan_id = callback.data.split("_")[1]
    plan = SUBSCRIPTION_PLANS.get(plan_id)
    
    if not plan:
        await callback.answer("Тариф не найден", show_alert=True)
        return
    
    builder = InlineKeyboardBuilder()
    
    # Добавляем кнопку оплаты в зависимости от системы
    if PAYMENT_SYSTEM == "telegram_stars":
        builder.button(text="💳 Оплатить через Stars", callback_data=f"pay_stars_{plan_id}")
    elif PAYMENT_SYSTEM == "cryptobot":
        builder.button(text="🪙 Оплатить криптой", callback_data=f"pay_crypto_{plan_id}")
    else:  # yookassa
        builder.button(text="💳 Оплатить картой", callback_data=f"pay_yookassa_{plan_id}")
    
    builder.button(text="⬅️ Назад", callback_data="subscription")
    builder.adjust(1)
    
    payment_text = (
        f"🛒 **Оформление подписки**\n\n"
        f"Тариф: *{plan['name']}*\n"
        f"Срок: {plan['duration_days']} дней\n"
        f"Трафик: {plan['traffic_gb']} GB\n"
        f"Цена: *{plan['price']}₽*\n\n"
        f"Нажмите 'Оплатить' для продолжения."
    )
    
    await callback.message.edit_text(
        text=payment_text,
        reply_markup=builder.as_markup(),
        parse_mode="Markdown"
    )


@router.callback_query(F.data.startswith("pay_yookassa_"))
async def callback_payment_yookassa(callback: CallbackQuery):
    """Оплата через ЮKassa"""
    plan_id = callback.data.split("_")[2]
    plan = SUBSCRIPTION_PLANS.get(plan_id)
    
    if not plan:
        await callback.answer("Тариф не найден", show_alert=True)
        return
    
    payment_text = (
        f"💳 **Оплата через ЮKassa**\n\n"
        f"Сумма: *{plan['price']}₽*\n\n"
        "Для оплаты нажмите кнопку ниже.\n"
        "Вы будете перенаправлены на страницу оплаты."
    )
    
    builder = InlineKeyboardBuilder()
    # В реальном проекте здесь будет ссылка на платежную форму ЮKassa
    builder.button(text="💳 Перейти к оплате", url="https://yookassa.ru/")
    builder.button(text="✅ Я оплатил", callback_data=f"payment_confirm_{plan_id}")
    builder.button(text="❌ Отмена", callback_data="subscription")
    builder.adjust(1)
    
    await callback.message.edit_text(
        text=payment_text,
        reply_markup=builder.as_markup(),
        parse_mode="Markdown"
    )


@router.callback_query(F.data.startswith("pay_crypto_"))
async def callback_payment_crypto(callback: CallbackQuery):
    """Оплата через CryptoBot"""
    plan_id = callback.data.split("_")[2]
    plan = SUBSCRIPTION_PLANS.get(plan_id)
    
    if not plan:
        await callback.answer("Тариф не найден", show_alert=True)
        return
    
    # Конвертация в USDT (примерный курс)
    usdt_amount = round(plan['price'] / 90, 2)
    
    payment_text = (
        f"🪙 **Оплата криптовалютой**\n\n"
        f"Сумма: *{usdt_amount} USDT* (~{plan['price']}₽)\n\n"
        "Поддерживаемые валюты:\n"
        "• USDT (TRC20)\n"
        "• BTC\n"
        "• ETH\n"
        "• TON"
    )
    
    builder = InlineKeyboardBuilder()
    builder.button(text="💰 Оплатить через CryptoBot", url="https://t.me/CryptoBot")
    builder.button(text="✅ Я оплатил", callback_data=f"payment_confirm_{plan_id}")
    builder.button(text="❌ Отмена", callback_data="subscription")
    builder.adjust(1)
    
    await callback.message.edit_text(
        text=payment_text,
        reply_markup=builder.as_markup(),
        parse_mode="Markdown"
    )


@router.callback_query(F.data.startswith("pay_stars_"))
async def callback_payment_stars(callback: CallbackQuery):
    """Оплата через Telegram Stars"""
    plan_id = callback.data.split("_")[2]
    plan = SUBSCRIPTION_PLANS.get(plan_id)
    
    if not plan:
        await callback.answer("Тариф не найден", show_alert=True)
        return
    
    # Конвертация в Stars (1 star ≈ 1.5₽)
    stars_amount = max(50, int(plan['price'] / 1.5))
    
    payment_text = (
        f"⭐ **Оплата через Telegram Stars**\n\n"
        f"Сумма: *{stars_amount} Stars*\n\n"
        "Оплата происходит внутри Telegram.\n"
        "Stars можно купить через @PremiumBot или в настройках Telegram."
    )
    
    builder = InlineKeyboardBuilder()
    # В реальном проекте используйте invoice с параметром stars_total_amount
    builder.button(text="⭐ Купить Stars", url="https://t.me/PremiumBot")
    builder.button(text="✅ Я оплатил", callback_data=f"payment_confirm_{plan_id}")
    builder.button(text="❌ Отмена", callback_data="subscription")
    builder.adjust(1)
    
    await callback.message.edit_text(
        text=payment_text,
        reply_markup=builder.as_markup(),
        parse_mode="Markdown"
    )


@router.callback_query(F.data.startswith("payment_confirm_"))
async def callback_payment_confirm(callback: CallbackQuery):
    """Подтверждение оплаты"""
    plan_id = callback.data.split("_")[2]
    plan = SUBSCRIPTION_PLANS.get(plan_id)
    
    # Здесь должна быть проверка реального платежа
    # В демо-режиме просто подтверждаем
    
    success_text = (
        "✅ **Оплата прошла успешно!**\n\n"
        f"Тариф: *{plan['name']}*\n"
        f"Срок действия: {plan['duration_days']} дней\n"
        f"Трафик: {plan['traffic_gb']} GB\n\n"
        "Ваша подписка активирована.\n"
        "Теперь вы можете получить ключ доступа в разделе '🔑 Ключи доступа'.\n\n"
        "Спасибо за выбор нашего сервиса! 🎉"
    )
    
    builder = InlineKeyboardBuilder()
    builder.button(text="🔑 Получить ключ", callback_data="keys")
    builder.button(text="⬅️ В меню", callback_data="back_menu")
    builder.adjust(1)
    
    await callback.message.edit_text(
        text=success_text,
        reply_markup=builder.as_markup(),
        parse_mode="Markdown"
    )
