from fastapi import FastAPI,HTTPException
from pydantic import BaseModel
from core import Search,search_properties,mortgage
from engine import answer
app=FastAPI(title="AQAR AI")
class Question(BaseModel): question:str
class Finance(BaseModel):
    price:float
    down_payment:float
    annual_rate:float
    years:int
@app.get("/health")
def health(): return {"status":"ok"}
@app.post("/properties")
def properties(q:Search): return search_properties(**q.model_dump())
@app.post("/finance")
def finance(q:Finance):
    try: return mortgage(**q.model_dump())
    except ValueError as e: raise HTTPException(422,str(e))
@app.post("/ask")
def ask(q:Question):
    try: return {"answer":answer(q.question)}
    except ValueError as e: raise HTTPException(422,str(e))
    except Exception: raise HTTPException(503,"AI unavailable")
