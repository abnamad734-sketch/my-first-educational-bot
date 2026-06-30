from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, filters
import google.generativeai as genai

# تم إدراج بياناتك وتوكن البوت ومفتاح Gemini هنا
BOT_TOKEN = "8862699675:AAFM_DEJy3fItxJbs9qyZV2Cj4B0png5b2c"
API_KEY = "AQ.Ab8RN6IMvclDcDclJLcifZNlsxvva9h1QsNYQ45Ec1BSEL5Mvw"

genai.configure(api_key=API_KEY)
model = genai.GenerativeModel('gemini-pro')

async def start(update, context):
    await update.message.reply_text("أهلاً بك في منصتك التعليمية الذكية!")

async def handle_message(update, context):
    # يقوم البوت بمعالجة الرسالة باستخدام نموذج Gemini
    response = model.generate_content(update.message.text)
    await update.message.reply_text(response.text)

if __name__ == '__main__':
    app = ApplicationBuilder().token(BOT_TOKEN).build()
    app.add_handler(CommandHandler('start', start))
    app.add_handler(MessageHandler(filters.TEXT, handle_message))
    print("البوت يعمل الآن!")
    app.run_polling()
