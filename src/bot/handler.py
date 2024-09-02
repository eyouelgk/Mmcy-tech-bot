# src/bot/handlers.py
from telegram import Update
from telegram.ext import CallbackContext
from nlp import process_message

async def start_command(update: Update, context: CallbackContext) -> None:
    await update.message.reply_text("Welcome to the Employee Chatbot! Type /help to see available commands.")

async def help_command(update: Update, context: CallbackContext) -> None:
    await update.message.reply_text("You can ask about HR policies, leave management, and more!")

async def handle_message(update: Update, context: CallbackContext) -> None:
    user_input = update.message.text
    response = process_message(user_input)
    update.message.reply_text(response)

    # Print to output
    
    # print(f'user ({update.message.chat.id}) in {message_type}: "{text}"')

    # response : str = handle_response(text)

    print('Bot:', response)
    await update.message.reply_text(response)

async def error(update: Update, context:CallbackContext):
    print(f'Update {update} caused error {context.error}')