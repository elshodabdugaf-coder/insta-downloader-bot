import telebot
import instaloader
import requests
import os

# 🔧 Sozlamalar
TOKEN = "6282966969:AAFskjGj-doRRZDunEkP2_pmw0ZtqBS2_ms"
bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def start(message):
    bot.send_message(message.chat.id, "👋 Salom! Menga Instagram post yoki reel linkini yuboring, men sizga videoni jo‘nataman 🎥")

@bot.message_handler(func=lambda message: True)
def download_instagram_video(message):
    insta_url = message.text

    if "instagram.com" not in insta_url:
        bot.send_message(message.chat.id, "❌ Iltimos, faqat Instagram link yuboring.")
        return

    bot.send_message(message.chat.id, "⏳ Video yuklanmoqda, biroz kuting...")

    loader = instaloader.Instaloader(save_metadata=False, download_video_thumbnails=False)

    try:
        shortcode = insta_url.split("/")[-2]
        post = instaloader.Post.from_shortcode(loader.context, shortcode)
        video_url = post.video_url

        # Videoni yuklab olish
        video_data = requests.get(video_url)
        with open("video.mp4", "wb") as f:
            f.write(video_data.content)

        # Video yuborish
        with open("video.mp4", "rb") as f:
            bot.send_video(message.chat.id, f, caption="🎬 Instagramdan yuklab olindi!")

        os.remove("video.mp4")

    except Exception as e:
        bot.send_message(message.chat.id, f"❌ Xato: {e}")

print("🤖 Bot ishga tushdi...")
bot.polling()
