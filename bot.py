
import os
import logging

from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import (
    Application,
    CommandHandler,
    CallbackQueryHandler,
    ContextTypes,
)

logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO,
)

# Configurações
TOKEN = "".join(os.getenv("BOT_TOKEN", "").split())
ADMIN_ID = "".join(os.getenv("ADMIN_TELEGRAM_ID", "").split())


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
        "criar": "➕ Criar função\n\nGerenciamento de funções será configurado.",
        "keys": "🔑 Gerar KEY\n\nGerenciamento de KEYs será configurado.",
        "clientes": "👥 Clientes\n\nConsulta de clientes será configurada.",
        "pacotes": "📦 Pacotes\n\nGerenciamento de pacotes será configurado.",
    }

    await query.edit_message_text(
        respostas.get(query.data, "Opção inválida.")
    )


def main():
    if not TOKEN:
        raise RuntimeError("BOT_TOKEN não configurado.")

    if not ADMIN_ID:
        raise RuntimeError("ADMIN_TELEGRAM_ID não configurado.")

    render_url = os.getenv("RENDER_EXTERNAL_URL", "").strip().rstrip("/")

    if not render_url:
        raise RuntimeError("RENDER_EXTERNAL_URL não configurada.")

    port = int(os.getenv("PORT", "10000"))

    app = Application.builder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(menu))

    logging.info("3105 ADMIN iniciado com webhook.")

    app.run_webhook(
        listen="0.0.0.0",
        port=port,
        url_path="webhook",
        webhook_url=f"{render_url}/webhook",
    )


if __name__ == "__main__":
    main()
