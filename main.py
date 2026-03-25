import os
import telebot
import google.generativeai as genai
from flask import Flask
from threading import Thread

# चाबियाँ (Environment Variables से आएंगी)
TELEGRAM_TOKEN = os.environ.get('TELEGRAM_TOKEN')
GEMINI_API_KEY = os.environ.get('GEMINI_API_KEY')

# जेमिनी सेटअप
genai.configure(api_key=GEMINI_API_KEY)
model = genai.GenerativeModel('gemini-1.5-flash')

bot = telebot.TeleBot(TELEGRAM_TOKEN)

# वेब सर्वर (Render को जगाए रखने के लिए)
app = Flask('')
@app.route('/')
def home():
    return "I am alive!"

def run():
    app.run(host='0.0.0.0', port=8080)

@bot.message_handler(func=lambda message: True)
def handle_message(message):
    try:
        user_query = message.text
        prompt = f"आप राज के असिस्टेंट हैं। UPSC छात्रों को हिंदी में जवाब दें। सवाल: {user_query}"
        response = model.generate_content(prompt)
        bot.reply_to(message, response.text)
    except Exception as e:
        print(f"Error: {e}")

def keep_alive():
    t = Thread(target=run)
    t.start()

if __name__ == "__main__":
    keep_alive()
    print("बॉट चालू है...")
    bot.infinity_polling()
  
