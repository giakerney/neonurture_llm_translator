import os
from fastapi import FastAPI
from pydantic import BaseModel
from dotenv import load_dotenv
from openai import OpenAI
load_dotenv()

client = OpenAI()

app = FastAPI()

class ClinicalNote(BaseModel):
    note_text: str

@app.post("/translate")
async def translate(note: ClinicalNote):

    prompt = prompt = f"""
You are assisting a neonatologist in preparing a draft explanation
for parents of an infant in the NICU.

Rewrite the following clinical documentation into clear,
compassionate, trauma-aware language that a family can understand.

This is a DRAFT for clinician review — not a message sent directly to families.

Rules:
- DO NOT provide medical advice
- DO NOT predict outcomes or risks
- DO NOT recommend treatments
- DO NOT invent or infer information
- DO NOT change clinical meaning
- Keep details accurate, neutral, and factual
- It is okay to acknowledge uncertainty
- Avoid jargon unless needed, and define it briefly if so
- Maintain a calm, respectful tone
- Do not give reassurance that is not supported by the note

Preserve exactly:
- names
- dates
- medication and device names
- measurements and units


    Clinical note:
    {note.note_text}
    """

    completion = client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=[
            {"role": "user", "content": prompt}
        ]
    )

    response = completion.choices[0].message.content

    return {"family_summary": response}
    