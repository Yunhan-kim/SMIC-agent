import logging
import io
from telegram import Update, InputFile
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, filters, ContextTypes

from modules.query_handler import handle_user_query

from config import TELEGRAM_TOKEN

# 로깅 설정
logging.basicConfig(format='%(asctime)s - %(name)s - %(levelname)s - %(message)s', level=logging.INFO)


# 메시지 핸들러
async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_input = update.message.text
    await update.message.reply_text(f"⏳ 요청 처리 중입니다...")

    result = handle_user_query(user_input)

    if result.get("error"):
        await update.message.reply_text(f"🚨 오류 발생: {result['error']}")
    else:
        if result.get("image"):
            await update.message.reply_photo(photo=InputFile(result["image"], filename="chart.png"))
        if result.get("text"):
            await update.message.reply_text(result["text"])

# 시작 명령어
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("👋 안녕하세요! SMIC 공장 AI Agent입니다. 질문을 입력해주세요.")

# 앱 실행
def main():
    app = ApplicationBuilder().token(TELEGRAM_TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))

    print("🤖 텔레그램 봇이 실행 중입니다...")
    app.run_polling()

if __name__ == "__main__":
    main()
