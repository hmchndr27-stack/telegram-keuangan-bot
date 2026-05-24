from telegram import Update
from telegram.ext import (
    ApplicationBuilder,
    CommandHandler,
    ContextTypes
)

import pandas as pd
from datetime import datetime
import os

TOKEN = "8846792953:AAFO1B2P7zzuDJCe_ijwzp8TCKwhPOuc10Q"

FILE_EXCEL = "keuangan.xlsx"

# =========================
# START
# =========================
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🔥 Bot keuangan aktif!\n\n"
        "Contoh:\n"
        "/catat makan 25000 bakso"
    )

# =========================
# CATAT PENGELUARAN
# =========================
async def catat(update: Update, context: ContextTypes.DEFAULT_TYPE):

    try:
        kategori = context.args[0]
        nominal = int(context.args[1])
        catatan = " ".join(context.args[2:])

        data_baru = {
            "Tanggal": [datetime.now().strftime("%Y-%m-%d %H:%M")],
            "Kategori": [kategori],
            "Nominal": [nominal],
            "Catatan": [catatan]
        }

        df_baru = pd.DataFrame(data_baru)

        # kalau file excel sudah ada
        if os.path.exists(FILE_EXCEL):
            df_lama = pd.read_excel(FILE_EXCEL)
            df = pd.concat([df_lama, df_baru], ignore_index=True)
        else:
            df = df_baru

        # simpan excel
        df.to_excel(FILE_EXCEL, index=False)

        await update.message.reply_text(
            f"✅ Pengeluaran berhasil dicatat\n\n"
            f"Kategori: {kategori}\n"
            f"Nominal: Rp{nominal:,}\n"
            f"Catatan: {catatan}"
        )

    except:
        await update.message.reply_text(
            "Format salah bro.\n\n"
            "Contoh:\n"
            "/catat makan 25000 bakso"
        )

# =========================
# APP
# =========================
app = ApplicationBuilder().token(TOKEN).build()

app.add_handler(CommandHandler("start", start))
app.add_handler(CommandHandler("catat", catat))

print("Bot keuangan berjalan...")

print("Bot online...")
app.run_polling(drop_pending_updates=True)