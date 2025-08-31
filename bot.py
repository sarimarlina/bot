from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, ContextTypes

# Masukkan token dari BotFather
TOKEN = "7927868640:AAEcwzIB5gOn8s9JP3RTA0JDyvuT6mzfXQw"

# Link channel / grup
JOIN_LINK = "t.me/asupanvidey_viral"

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    username = f"@{user.username}" if user.username else user.first_name

    # Tombol Join
    keyboard = [
        [InlineKeyboardButton("📢 Join Dulu", url=JOIN_LINK),
         InlineKeyboardButton("📢 Join Dulu", url=JOIN_LINK)],
        [InlineKeyboardButton("📢 Join Dulu", url=JOIN_LINK),
         InlineKeyboardButton("📢 Join Dulu", url=JOIN_LINK)],
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)

    # Pesan utama (pakai HTML + \n untuk enter)
    text = (
        f"<b>Hello {username}</b> 👋\n\n"
        "Anda harus bergabung di <b>Channel/Grup </b> saya terlebih dahulu "
        "untuk melihat file yang saya bagikan.\n\n"
        "➡️ Silakan klik tombol di bawah untuk <b>Join</b>"
    )

    await update.message.reply_text(
        text,
        reply_markup=reply_markup,
        parse_mode="HTML"
    )

if __name__ == "__main__":
    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))

    print("Bot jalan...")
    app.run_polling()