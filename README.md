````md id="m4q8zn"
# AI Lead Qualification System

This project is an AI-powered Lead Qualification System built for the Dream Reflection Media AI Engineer Assessment.

The system helps businesses automatically:

- Analyze incoming leads
- Generate lead scores
- Categorize leads (HOT / WARM / COLD)
- Generate professional AI email replies
- Store lead history

---

# Tech Stack

Frontend:
- HTML
- Tailwind CSS
- JavaScript

Backend:
- FastAPI
- Python

AI Model:
- OpenRouter API
- DeepSeek Chat Model

---

# Features

## AI Lead Analysis
The AI analyzes:
- Business type
- Requirements
- Budget

Then generates:
- Lead Score
- Lead Category
- Reasoning
- Professional Email Reply

---

# Project Structure

```bash
kea-ai-assignment/
│
├── backend/
│   ├── main.py
│   ├── .env
│   ├── leads.json
│
├── frontend/
│   ├── index.html
│
├── .gitignore
├── README.md
````

---

# Setup Instructions

## 1. Clone Repository

```bash
git clone <your-github-link>
```

---

## 2. Create Virtual Environment

```bash
python -m venv venv
```

---

## 3. Activate Virtual Environment

Windows:

```bash
venv\Scripts\activate
```

---

## 4. Install Dependencies

```bash
pip install fastapi uvicorn openai python-dotenv
```

---

## 5. Add Environment Variables

Create `.env` file inside backend folder.

```env
OPENROUTER_API_KEY=your_api_key_here
```

---

## 6. Run Backend

```bash
uvicorn main:app --reload
```

---

## 7. Run Frontend

Open `index.html` using Live Server.

---

# API Endpoint

## POST `/analyze-lead`

### Input

```json
{
  "name": "John",
  "email": "john@gmail.com",
  "business_type": "E-commerce",
  "requirement": "Need AI chatbot",
  "budget": "$5000"
}
```

---

# Example Output

```json
{
  "success": true,
  "result": "Lead Score: 90..."
}
```

---

# AI Workflow

1. User submits lead form
2. Frontend sends request to FastAPI backend
3. Backend sends prompt to AI model
4. AI generates:

   * Lead score
   * Category
   * Reasoning
   * Email reply
5. Result displayed on UI
6. Lead stored in JSON database

---

# Future Improvements

* CRM Integration
* Email Automation
* Dashboard Analytics
* Multi-user Authentication
* Lead Filtering
* AI Follow-up Automation

---

# Loom Video

Add Loom video link here.

---

# Author

Atul Gadage

```
```
