import os
from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes

BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN", "9236497062:AAFvoNjgxeOG6m6mDJntGxjADyYaktLN5o8")
CHAT_ID = int(os.getenv("TELEGRAM_CHAT_ID", "9128194885"))
INTERVALO_SEGUNDOS = 15 * 60  # 15 minutos


async def enviar_mensagem_periodica(context: ContextTypes.DEFAULT_TYPE) -> None:
    """Callback executado automaticamente pelo JobQueue."""
    texto = "⏰ Lembrete automático do @no_meuquadrado (a cada 15 minutos)."
    await context.bot.send_message(chat_id=CHAT_ID, text=texto)


async def status(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Comando /status para verificar se o agendamento está ativo."""
    jobs = context.job_queue.get_jobs_by_name("msg_15min")
    if jobs:
        next_run = jobs[0].next_t
        await update.message.reply_text(f"Ativo. Próximo envio: {next_run}")
    else:
        await update.message.reply_text("Nenhum job ativo.")


def main() -> None:
    app = Application.builder().token(BOT_TOKEN).build()

    # Agenda a tarefa a cada 15 minutos (first=5 envia o primeiro teste após 5s)
    app.job_queue.run_repeating(
        enviar_mensagem_periodica,
        interval=INTERVALO_SEGUNDOS,
        first=5,
        name="msg_15min",
    )

    app.add_handler(CommandHandler("status", status))

    print("Bot rodando...")
    app.run_polling(allowed_updates=Update.ALL_TYPES)


if __name__ == "__main__":
    main()