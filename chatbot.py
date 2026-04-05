from telegram import Update, ReplyKeyboardMarkup
from telegram.ext import ApplicationBuilder, MessageHandler, filters, ContextTypes, CommandHandler
import os

TOKEN = os.getenv("TOKEN")
ADMIN_ID = 8295431681 

user_dict = {}

# ================= MENU =================
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        ["Cuti Tahunan", "Cuti Sakit"],
        ["Cuti Besar", "Cuti Melahirkan"],
        ["Cuti Alasan Penting", "Cuti Bersama"],
        ["Syarat Cuti", "Tanya Admin"]
    ]

    reply_markup = ReplyKeyboardMarkup(keyboard, resize_keyboard=True)

    await update.message.reply_text(
        "Halo 👋\n"
        "Saya chatbot layanan informasi cuti.\n\n"
        "Silakan pilih menu di bawah ini:",
        reply_markup=reply_markup
    )

# ================= HANDLE USER =================
async def handle_user(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text.lower()
    user_id = update.message.chat_id
    nama_user = update.message.from_user.first_name

    if text == "cuti tahunan":
        reply = "Cuti tahunan adalah cuti yang diberikan kepada pegawai setiap tahun selama 12 hari kerja setelah bekerja minimal 1 tahun."

    elif text == "cuti sakit":
        reply = "Cuti sakit diberikan jika pegawai sakit dan harus melampirkan surat dokter."

    elif text == "cuti besar":
        reply = "Cuti besar diberikan kepada pegawai yang telah bekerja dalam jangka waktu tertentu sesuai kebijakan instansi."

    elif text == "cuti melahirkan":
        reply = "Cuti melahirkan diberikan kepada pegawai wanita sebelum dan sesudah melahirkan sesuai ketentuan."

    elif text == "cuti alasan penting":
        reply = "Cuti ini diberikan untuk keperluan mendesak seperti keluarga sakit atau kepentingan penting lainnya."

    elif text == "cuti bersama":
        reply = "Cuti bersama ditetapkan oleh pemerintah dan biasanya mengurangi jatah cuti tahunan."

    elif text == "syarat cuti":
        reply = "Syarat cuti biasanya meliputi pengajuan sebelumnya dan persetujuan atasan."

    elif text == "tanya admin":
        reply = "Silakan tulis pertanyaan kamu, nanti akan diteruskan ke admin ya 🙏"

    else:
        #kirim ke admin TANPA format /balas
        msg = await context.bot.send_message(
            chat_id=ADMIN_ID,
            text=f"📩 Pesan dari user\n"
                 f"👤 Nama: {nama_user}\n"
                 f"🆔 ID: {user_id}\n"
                 f"💬 Pesan: {text}\n\n"
                 f"👉 Balas pesan ini dengan cara REPLY saja"
        )

        # simpan mapping
        user_dict[msg.message_id] = user_id

        reply = "Pertanyaan kamu sudah diteruskan ke admin. Mohon ditunggu balasannya 🙏"

    await update.message.reply_text(reply)

# ================= HANDLE ADMIN (REPLY) =================
async def handle_admin(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.message.chat_id == ADMIN_ID:

        # hanya proses jika admin reply pesan
        if update.message.reply_to_message:
            msg_id = update.message.reply_to_message.message_id

            if msg_id in user_dict:
                user_id = user_dict[msg_id]
                pesan = update.message.text

                await context.bot.send_message(
                    chat_id=user_id,
                    text=f"👨‍💼 Admin:\n{pesan}"
                )

# ================= MAIN =================
app = ApplicationBuilder().token(TOKEN).build()

app.add_handler(CommandHandler("start", start))

# pesan dari user
app.add_handler(MessageHandler(filters.TEXT & ~filters.User(ADMIN_ID), handle_user))

# balasan dari admin (reply)
app.add_handler(MessageHandler(filters.TEXT & filters.User(ADMIN_ID), handle_admin))

app.run_polling()