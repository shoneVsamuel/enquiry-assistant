# 🎓 BrightPath Academy — AI Enquiry Assistant

An AI-powered educational enquiry assistant that handles course queries, captures leads, and triggers follow-up reminders — built with a RAG pipeline and WhatsApp-style chat interface.

---

## 🧠 Architecture

**Input → Process → Output**

**INPUT**
The user types a message in the WhatsApp-style chat UI (HTML/JS frontend).
The message is sent via POST request to the FastAPI backend.

**PROCESS**
The FastAPI gateway receives the message and passes it to the Intent Classifier.
The classifier routes it into one of three branches:

| Intent | Trigger Keywords | Action |
|--------|-----------------|--------|
| Course Query | fee, course, duration, eligibility | RAG pipeline queries the course catalog PDF using LangChain + FAISS, retrieves relevant chunks, sends to Groq LLaMA for a natural language answer |
| Lead Capture | enroll, register, interested, join | Extracts name and phone number, saves to SQLite database |
| Follow-up | call me, remind, follow up, update | APScheduler queues a follow-up reminder logged every minute |

All three branches feed into the Groq LLaMA response generator which formats the final reply.

**OUTPUT**
The formatted reply is returned to the chat UI and displayed as a WhatsApp-style message bubble.

---

**Flow Diagram**

```
User
 │
 ▼
WhatsApp Chat UI (frontend/index.html)
 │  POST /message
 ▼
FastAPI Gateway (main.py + routes.py)
 │
 ▼
Intent Classifier (classifier.py)
 │
 ├──── course_query ────► RAG Pipeline (rag.py)
 │                         LangChain + FAISS + course_catalog.pdf
 │                         └──► Groq LLaMA generates answer
 │
 ├──── lead_capture ────► SQLite Database (models.py)
 │                         Saves name, phone, course interest
 │
 └──── followup ────────► APScheduler (scheduler.py)
                           Logs follow-up reminder every 1 min
 │
 ▼
Response sent back to Chat UI
 │
 ▼
User receives reply
