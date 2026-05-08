
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from dotenv import load_dotenv
from openai import OpenAI
import os
import json

# Load environment variables
load_dotenv()

# Debug API Key
print("API KEY:", os.getenv("OPENROUTER_API_KEY"))

# OpenRouter Client
client = OpenAI(
    api_key=os.getenv("OPENROUTER_API_KEY"),
    base_url="https://openrouter.ai/api/v1"
)

# FastAPI App
app = FastAPI()

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Request Body Model
class LeadData(BaseModel):
    name: str
    email: str
    business_type: str
    requirement: str
    budget: str

# API Route
@app.post("/analyze-lead")
def analyze_lead(data: LeadData):

    # AI Prompt
    prompt = f"""
You are an AI Lead Qualification Assistant.

Analyze the following business lead and return the response EXACTLY in this format.

Lead Score: <score>

Category: <HOT LEAD or WARM LEAD or COLD LEAD>

Reason:
<short reason>

Professional Reply:
<professional personalized reply>

Lead Information:
Name: {data.name}
Business Type: {data.business_type}
Requirement: {data.requirement}
Budget: {data.budget}
"""

    # AI Response
    response = client.chat.completions.create(
        model="openai/gpt-3.5-turbo",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    # Extract Result
    result = response.choices[0].message.content

    # Save Lead
    lead_record = {
        "name": data.name,
        "email": data.email,
        "business_type": data.business_type,
        "requirement": data.requirement,
        "budget": data.budget,
        "ai_result": result
    }

    # Read Existing Leads
    try:
        with open("leads.json", "r") as file:
            leads = json.load(file)
    except:
        leads = []

    # Append New Lead
    leads.append(lead_record)

    # Save JSON
    with open("leads.json", "w") as file:
        json.dump(leads, file, indent=4)

    # Return Response
    return {
        "success": True,
        "result": result
    }

