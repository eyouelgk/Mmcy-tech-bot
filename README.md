# MMCY-Tech-Chatbot
# Telegram Employee Chatbot

## Overview

This is a Telegram bot designed to assist employees by giving information about HR policies.
It uses the `python-telegram-bot` library to construct the telegram bot, `chromadb` as a vector database and retriever, `LangChain` to build the application, and `Cohere` as the provider for Chat and Embedding models.

## Features

- Handles knowledge-base-specific queries.
- Stores knowledge in the form of a vector store for efficient and quick similarity search through vast amount of data.
- Retrieves documents and information for use of the Chat Model using Retrieval-Augmented Generation (RAG).
- Makes use of the latest generation of Chat Models by the likes of OpenAI, Meta, Anthropic and Cohere to provide natural and easily understandable responses.

## Setup Instructions

1. Clone the repository.

2. Set up a virtual environment (`.venv`).

3. Install dependencies using `pip`

```
pip install -r requirements.txt
```


4. Configure environment variables in `.env`.  Save the `Cohere` API key as `COHERE_API_KEY` and the `Telegram` API token as `TOKEN`. They can be acquired at the account dashboard in the `Cohere` website and in `Telegram Botfather`, respectively.
   
```
COHERE_API_KEY = <Cohere API key>
TOKEN = <Bot API Token from Botfather>
```

5. Copy all the PDF files that contain the information to be used by the bot into the `data/` folder.

6. Run the bot

```  
python src/main.py
```

Rerun the bot whenever there is change to the contents of `data/` folder.

## Folder Structure

- `src/`: Core application code.
- `data/`: Data files in PDF format to be used as knowledge base.


## Application Architecture

![architecture](https://github.com/user-attachments/assets/98f83ed9-2112-4875-8746-42a165a3b316)
