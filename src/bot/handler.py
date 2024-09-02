# src/bot/handlers.py
from telegram import Update
from telegram.ext import CallbackContext
from src.bot.nlp import process_message

def start(update: Update, context: CallbackContext) -> None:
    update.message.reply_text("Welcome to the Employee Chatbot! Type /help to see available commands.")

def help_command(update: Update, context: CallbackContext) -> None:
    update.message.reply_text("You can ask about HR policies, leave management, and more!")

def handle_message(update: Update, context: CallbackContext) -> None:
    user_input = update.message.text
    response = process_message(user_input)
    update.message.reply_text(response)
