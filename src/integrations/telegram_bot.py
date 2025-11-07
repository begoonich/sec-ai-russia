import os
import logging
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes
from src.ai_engine.doc_analyzer import analyze_document
from src.utils.report_exporter import export_compliance_report

logging.basicConfig(level=logging.INFO)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Привет! Отправьте PDF-документ для анализа на соответствие требованиям.")

async def handle_document(update: Update, context: ContextTypes.DEFAULT_TYPE):
    file = await update.message.document.get_file()
    file_path = f"data/user_uploads/{update.message.document.file_name}"
    await file.download_to_drive(file_path)

    # Проверка подписи
    from src.utils.pdf_signature import verify_pdf_signature
    if not verify_pdf_signature(file_path):
        await update.message.reply_text("⚠️ Документ не имеет доверенной цифровой подписи!")
        return

    # Анализ
    result = analyze_document(file_path)
    report_path = export_compliance_report(result, format='cb_rf')

    await update.message.reply_document(document=open(report_path, 'rb'), filename="report_cb_rf.xlsx")
    await update.message.reply_text(f"✅ Анализ завершён. Найдено {len(result['gaps'])} несоответствий.")

def main():
    token = os.getenv("TELEGRAM_BOT_TOKEN")
    if not token:
        raise ValueError("TELEGRAM_BOT_TOKEN не задан в переменных окружения")
    app = Application.builder().token(token).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.Document.PDF, handle_document))
    app.run_polling()

if __name__ == "__main__":
    main()
