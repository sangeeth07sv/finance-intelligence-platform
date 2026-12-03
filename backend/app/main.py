import os
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from .inference import scenario

app=FastAPI(title='Scenario Atlas')
app.add_middleware(CORSMiddleware,allow_origins=os.getenv("FRONTEND_ORIGINS","http://localhost:3000").split(","),allow_methods=["GET","POST"],allow_headers=["Content-Type"])

class Input(BaseModel):
    revenue: float = Field(ge=0,le=1e9)
    cost: float = Field(ge=0,le=1e9)
    shock: float = Field(ge=-100,le=100)

@app.get("/health")
def health():
    return {"status":"ok"}

@app.post("/analyze")
def analyze(data: Input):
    return scenario(data.revenue,data.cost,data.shock)

import csv
import re
from pathlib import Path

@app.get("/sample")
def sample():
    with Path(__file__).with_name("sample.csv").open() as source:
        return [{"month": row["month"], "revenue": int(row["revenue"]), "cost": int(row["cost"])}
                for row in csv.DictReader(source)]

class Question(BaseModel):
    question: str = Field(min_length=3, max_length=300)

@app.post("/answer")
def answer(data: Question):
    rows = sample()
    recent = rows[-1]
    terms = set(re.findall(r"[a-z]+", data.question.lower()))
    if terms & {"margin", "profit", "cash", "surplus"}:
        value = recent["revenue"] - recent["cost"]
        result = f"The illustrative operating surplus was ${value:,} in {recent['month']}."
    elif terms & {"trend", "growth"}:
        value = (recent["revenue"] / rows[0]["revenue"] - 1) * 100
        result = f"Sample revenue increased {value:.1f}% between {rows[0]['month']} and {recent['month']}."
    elif terms & {"revenue", "cost", "costs"}:
        result = f"In {recent['month']}, sample revenue was ${recent['revenue']:,} and cost was ${recent['cost']:,}."
    else:
        return {"answer": "The sample does not contain evidence for that question.", "source": None}
    return {"answer": result, "source": "backend/app/sample.csv • synthetic records • 2026-08 to 2026-11"}
