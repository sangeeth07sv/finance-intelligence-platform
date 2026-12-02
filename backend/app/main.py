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
