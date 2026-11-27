
import os
import logging
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import (
    Application,
    CommandHandler,
    CallbackQueryHandler,
    ContextTypes,
)

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

ADMIN_ID = os.getenv("ADMIN_TELEGRAM_ID")
BOT_TOKEN = os.getenv("BOT_TOKEN")


def is_admin(user_id):
    return ADMIN_ID is not None and str(user_id) == ADMIN_ID


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not is_admin(update.effective_user.id):
        await update.message.reply_text("Acesso não autorizado.")
        return

    keyboard = [
        [InlineKeyboardButton("➕ Criar função", callback_data="create")],
        [InlineKeyboardButton("🔑 Gerar KEY", callback_data="key")],
        [InlineKeyboardButton("👥 Clientes", callback_data="clients")],
        [InlineKeyboardButton("📦 Pacotes", callback_data="packages")],
    ]

    await update.message.reply_text(
        "🛠️ 3105 ADMIN\n\nPainel administrativo iniciado.",
        reply_markup=InlineKeyboardMarkup(keyboard),
    )


async def menu_callback(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    if not is_admin(query.from_user.id):
        await query.edit_message_text("Acesso não autorizado.")
        return

    messages = {
        "create": "Para cadastrar funções, vamos configurar o banco de dados.",
        "key": "Para gerar KEYs, vamos configurar as licenças.",
        "clients": "A consulta de clientes será conectada ao banco de dados.",
        "packages": "O envio de pacotes será configurado na próxima etapa.",
    }

    await query.edit_message_text(messages.get(query.data, "Opção inválida."))


async def main():
    if not BOT_TOKEN or not ADMIN_ID:
        raise RuntimeError(
            "Configure BOT_TOKEN e ADMIN_TELEGRAM_ID nas variáveis de ambiente."
        )

    app = Application.builder().token(BOT_TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(menu_callback))

    logger.info("3105 ADMIN iniciado.")
    await app.initialize()
    await app.start()
    await app.updater.start_polling()
    await app.updater.wait_until_closed()


if __name__ == "__main__":
    import asyncio
    asyncio.run(main())
