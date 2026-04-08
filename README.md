# AI Financial Assistant

A full-stack AI-powered personal finance application with a FastAPI backend and React frontend. It uses RAG (Retrieval-Augmented Generation) with OpenAI GPT-4o to answer financial questions, analyzes simulated transaction data, and displays spending charts.

## Setup

### Prerequisites
- Python 3.10+
- Node.js 18+
- An OpenAI API key

### Backend

```bash
cd backend
pip install -r requirements.txt
cp .env.example .env
```

Edit `.env` and replace `your_openai_api_key_here` with your actual OpenAI API key:

```
OPENAI_API_KEY=sk-...
```

Start the backend server:

```bash
uvicorn main:app --reload
```

The API will be available at `http://localhost:8000`.

### Frontend

```bash
cd frontend
npm install
npm run dev
```

The app will be available at `http://localhost:5173`.

## Features

- **AI Chat Coach** — Ask questions about your finances. The assistant uses RAG over financial knowledge docs (budgeting, investing, loans, credit) and has access to your transaction summary.
- **Transaction Panel** — Browse 3 months of simulated transactions, filter by category, and view a donut chart breakdown of spending.
- **Spending Summary Bar** — See income, expenses, and net at a glance across every screen.

## Project Structure

```
FinancialAgent/
  backend/
    main.py              # FastAPI app, chat endpoint, transaction endpoints
    rag.py               # LangChain FAISS vector store for financial docs
    transactions.py      # Simulated transaction data generator
    financial_docs/      # Markdown knowledge base (budgeting, investing, loans, credit)
    requirements.txt
    .env.example
  frontend/
    src/
      App.jsx            # Root component, tab navigation, summary bar
      components/
        Chat.jsx         # Chat UI with suggested questions
        MessageBubble.jsx
        TransactionPanel.jsx
        SpendingChart.jsx  # Recharts donut chart
      styles/            # CSS modules per component
    index.html
    vite.config.js       # Proxies /api to localhost:8000
    package.json
```
