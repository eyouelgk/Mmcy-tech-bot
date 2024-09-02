# MMCY-Tech-Chatbot
# Telegram Employee Chatbot

## Overview
This is a Telegram bot designed to assist employees with HR policies, leave management, employee benefits, and other common inquiries. It uses the `python-telegram-bot` library, `spaCy` for NLP, `FAISS` for document retrieval, and a transformer model for understanding complex language tasks.

## Features
- Handles employee-specific queries.
- Retrieves documents and information using Retrieval-Augmented Generation (RAG).
- Uses Docker for containerization and CI/CD pipelines for automated deployment.

## Setup Instructions
1. Clone the repository.
2. Set up a virtual environment.
3. Install dependencies using `pip install -r requirements.txt`.
4. Configure environment variables in `config/secrets.yaml`.
5. Run the bot using `python src/bot/main.py`.

## Folder Structure
- `src/`: Core application code.
- `data/`: Data files for NLP and document retrieval.
- `config/`: Configuration files for the bot.
- `scripts/`: Utility scripts for testing and deployment.

## Deployment
The bot is Dockerized for consistent deployment across environments. Use `docker-compose up` to start the bot in a containerized environment.

