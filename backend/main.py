from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from database import init_db
from llm import get_sql_from_text, execute_query, generate_insights
import os
from dotenv import load_dotenv

load_dotenv()

app = FastAPI(title="FMCG Text-to-SQL API")

# Setup CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], # For development, allow all
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize DB on startup
@app.on_event("startup")
def startup_event():
    init_db()

class QueryRequest(BaseModel):
    question: str
    
class QueryResponse(BaseModel):
    question: str
    sql: str
    results: dict | list | None = None
    insights: str
    error: str | None = None

@app.post("/api/query", response_model=QueryResponse)
def ask_question(request: QueryRequest):
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        raise HTTPException(status_code=500, detail="Gemini API Key not configured")
        
    # 1. Get SQL
    try:
        sql_query = get_sql_from_text(request.question, api_key)
    except Exception as e:
        return QueryResponse(question=request.question, sql="", insights="", error=f"Text-to-SQL failed: {e}")
        
    # 2. Execute Query
    results = execute_query(sql_query)
    
    if "error" in results:
        return QueryResponse(question=request.question, sql=sql_query, insights="", error=results["error"])
        
    # 3. Generate Insights
    try:
        insights = generate_insights(request.question, results, api_key)
    except Exception as e:
        insights = f"Could not generate insights: {e}"
        
    return QueryResponse(
        question=request.question,
        sql=sql_query,
        results=results.get("data", []),
        insights=insights
    )

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
