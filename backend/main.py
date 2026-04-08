import os
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Optional
from openai import OpenAI
from dotenv import load_dotenv

from transactions import generate_transactions, get_spending_summary
from rag import FinancialRAG

load_dotenv()

app = FastAPI(title="AI Financial Assistant")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
rag = FinancialRAG()

TRANSACTIONS = generate_transactions(months=3)
SPENDING_SUMMARY = get_spending_summary(TRANSACTIONS)

SYSTEM_PROMPT = """You are a knowledgeable and friendly AI Financial Assistant. You help users with:
- Understanding their spending patterns and financial health
- Budgeting advice and strategies
- Investment guidance and recommendations
- Loan and debt management advice
- Credit score improvement tips
- General financial planning

You have access to the user's transaction data and financial knowledge documents.
When analyzing spending, be specific and reference the actual numbers.
Give actionable, practical advice. Be encouraging but honest about areas of improvement.
Format responses with markdown for clarity (use bullet points, bold text, headers when appropriate).
Keep responses concise but thorough. Always end with 1-2 specific action items."""


class Message(BaseModel):
    role: str
    content: str


class ChatRequest(BaseModel):
    messages: List[Message]


class ChatResponse(BaseModel):
    response: str


@app.get("/api/transactions")
def get_transactions(limit: int = 50):
    return {"transactions": TRANSACTIONS[:limit]}


@app.get("/api/spending-summary")
def get_spending():
    return SPENDING_SUMMARY


@app.post("/api/chat", response_model=ChatResponse)
def chat(request: ChatRequest):
    if not os.getenv("OPENAI_API_KEY"):
        raise HTTPException(status_code=500, detail="OpenAI API key not configured")

    # Get the last user message for RAG context
    user_messages = [m for m in request.messages if m.role == "user"]
    last_user_msg = user_messages[-1].content if user_messages else ""

    # Retrieve relevant financial knowledge
    rag_context = rag.retrieve(last_user_msg)

    # Build spending context
    spending_ctx = f"""User's Financial Summary (last 3 months):
Total Income: ${SPENDING_SUMMARY['total_income']:,.2f}
Total Expenses: ${SPENDING_SUMMARY['total_expenses']:,.2f}
Net: ${SPENDING_SUMMARY['net']:,.2f}

Spending by Category:
""" + "\n".join([f"- {cat}: ${amt:,.2f}" for cat, amt in SPENDING_SUMMARY["by_category"].items()])

    # Build messages for OpenAI
    system_with_context = f"""{SYSTEM_PROMPT}

---
RELEVANT FINANCIAL KNOWLEDGE:
{rag_context}

---
{spending_ctx}
"""

    messages = [{"role": "system", "content": system_with_context}]
    for msg in request.messages:
        messages.append({"role": msg.role, "content": msg.content})

    response = client.chat.completions.create(
        model="gpt-4o",
        messages=messages,
        temperature=0.7,
        max_tokens=1000,
    )

    return ChatResponse(response=response.choices[0].message.content)


@app.get("/api/health")
def health():
    return {"status": "ok"}
