# CaseFiles: Detective AI Assistant

A beginner Python project that uses RAG to answer questions about a fictional museum theft. It searches local case files and answers with source citations.

## Features

- Search evidence, suspect statements, and witness accounts.
- Save embeddings in a JSON file for reuse.
- Get the current time and city weather through tools.

## Setup

Create a virtual environment and install dependencies:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install openai python-dotenv numpy requests
```

Create a `.env` file with your server and model settings:

```dotenv
BASE_URL=http://localhost:11434/v1
API_KEY=ollama
MODEL=your-chat-model
EMBED_MODEL=your-embedding-model
KB_FOLDER=knowledge_base
VECTOR_STORE=knowledge_base/vector_store.json
DEBUG=False
```

Use a chat model that supports tool calling and an embedding model available on your server. The URL above is an example for local Ollama.

Run from the project folder:

```powershell
.\.venv\Scripts\python.exe ai_assistant.py
```

Wait for `SUBHAM:` before typing. Enter `exit` to quit.

## Try it

- When was the portrait last confirmed on the wall?
- What was Leo Park's alibi?
- Who stole the portrait?

<!-- 
Case files are in `knowledge_base/`. Test questions are in `rag_evaluation/rag_test_queries.txt`.

If you change case files or the embedding model, remove `knowledge_base/vector_store.json` and restart to rebuild it. -->

<!-- ![Project screenshot](image-1.png) -->
