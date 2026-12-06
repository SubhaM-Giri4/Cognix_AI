# CaseFiles: Detective AI Assistant

**One missing portrait. Four suspects. What does the evidence actually say?**

Meet CaseFiles, a Python detective assistant powered by Retrieval-Augmented Generation (RAG). Explore a fictional museum theft, question alibis, and follow the clues through conversations backed by local case documents.

## Features

- **Search by meaning:** Find relevant clues using embeddings and cosine similarity.
- **Trace the sources:** Answers cite case filenames and chunk IDs.
- **Question the alibis:** Explore suspect statements, witness accounts, and timelines.
- **Handle uncertainty:** Prompted to separate claims from evidence and acknowledge missing facts.
- **Reuse the evidence index:** Save embeddings in JSON for faster startup on later runs.
- **Choose tools during conversation:** Search the case, check the current time, or fetch city weather.
- **Keep the conversation going:** Ask follow-up questions with in-session chat history.

Built with Python, NumPy, and the OpenAI client, with the retrieval logic written directly in the project.

## Setup

Create a virtual environment and install dependencies:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install openai python-dotenv numpy requests
```

Configure your model server and local settings before running. The project needs a chat model with tool calling and an embedding model.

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
