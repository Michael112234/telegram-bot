import os
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import (
    Application, CommandHandler, CallbackQueryHandler, ContextTypes
)

TOKEN = os.environ["BOT_TOKEN"]

WELCOME = (
    "⚙️ Welcome To Customer Service Chat 💬!\n\n"
    "Main Commands:\n"
    "/config to change general options\n"
    "/wallets to see your balances\n"
    "/trades to open your trades monitor\n"
    "/snipes to list your current snipes\n"
    "/balance to do a quick balance check\n\n"
    "Select a category from the list provided."
)

ROWS = [
    ["Upd Balance", "Buy", "Positions"],
    ["Limit Orders", "DCA Orders", "Copy Trade"],
    ["Sniper", "Trenches", "Referrals"],
    ["Watchlist", "Withdraw", "Migration"],
    ["Chk Balance", "High Gas Fee", "Claim"],
    ["Validate", "Pending", "Revoke Stuck"],
    ["BUYBACK", "SWAP", "ADD MAINNET"],
    ["UPD MINNER", "Settings", "Help"],
    ["Refresh"],
]

def keyboard():
    return InlineKeyboardMarkup([
        [InlineKeyboardButton(label, callback_data=label) for label in row]
        for row in ROWS
    ])

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(WELCOME, reply_markup=keyboard())

async def on_button(update: Update, context: ContextTypes.DEFAULT_TYPE):
    q = update.callback_query
    await q.answer()
    if q.data == "Refresh":
        await q.edit_message_text(WELCOME, reply_markup=keyboard())
    else:
        await q.message.reply_text(f"'{q.data}' is not implemented yet.")

def main():
    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(on_button))
    app.run_polling()

if __name__ == "__main__":
    main()
