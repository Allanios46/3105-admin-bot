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

TOKEN = os.getenv("BOT_TOKEN")
ADMIN_ID = os.getenv("ADMIN_TELEGRAM_ID")


def autorizado(user_id):
    return ADMIN_ID and str(user_id) == ADMIN_ID


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not autorizado(update.effective_user.id):
        await update.message.reply_text("Acesso não autorizado.")
        return

    teclado = [
        [InlineKeyboardButton("➕ Criar função", callback_data="criar")],
        [InlineKeyboardButton("🔑 Gerar KEY", callback_data="keys")],
        [InlineKeyboardButton("👥 Clientes", callback_data="clientes")],
        [InlineKeyboardButton("📦 Pacotes", callback_data="pacotes")],
    ]

    await update.message.reply_text(
        "🛠️ 3105 ADMIN\n\nBem-vindo ao painel!",
        reply_markup=InlineKeyboardMarkup(teclado),
    )


async def menu(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    if not autorizado(query.from_user.id):
        await query.edit_message_text("Acesso não autorizado.")
        return

    respostas = {
        "criar": "Informe o nome da função. Na próxima etapa vamos adicionar o recebimento do arquivo .3105.",
        "keys": "Gerenciamento de KEYs será configurado.",
        "clientes": "Consulta de clientes será configurada.",
        "pacotes": "Gerenciamento de pacotes será configurado.",
    }

    await query.edit_message_text(respostas.get(query.data, "Opção inválida."))


def main():
    if not TOKEN or not ADMIN_ID:
        raise RuntimeError("BOT_TOKEN e ADMIN_TELEGRAM_ID precisam ser configurados.")

    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(menu))

    logging.info("3105 ADMIN iniciado.")
    app.run_polling()


if __name__ == "__main__":
    main()
