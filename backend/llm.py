import google.generativeai as genai
import os
from dotenv import load_dotenv
from database import engine
import pandas as pd
from sql_generator import validate_sql, clean_sql_output

load_dotenv()

# We will initialize it when a request comes in or using an env variable
# genai.configure(api_key=os.environ["GEMINI_API_KEY"])

SCHEMA_PROMPT = """
You are a PostgreSQL/SQLite expert.
We have an FMCG database with the following tables:

1. `products` (product_id, product_name, category, price)
2. `stores` (store_id, region, format)
3. `sales_promotions` (id, week_date, store_id, product_id, promotion_type, units_sold, revenue)
4. `inventory` (id, week_date, store_id, product_id, opening_stock, units_received, units_sold, closing_stock, stockout)

Generate ONLY a valid SQL SELECT query to answer the user's question. No explanation.
Ensure you JOIN tables appropriately using store_id and product_id.
"""

def get_sql_from_text(question: str, api_key: str) -> str:
    genai.configure(api_key=api_key)
    model = genai.GenerativeModel('gemini-1.5-pro')
    prompt = f"{SCHEMA_PROMPT}\nUser Question: {question}\n\nGenerate SQL:"
    
    response = model.generate_content(prompt)
    raw_sql = response.text
    
    return clean_sql_output(raw_sql)

def execute_query(sql: str) -> dict:
    if not validate_sql(sql):
        return {"error": "Invalid SQL: Only SELECT operations are allowed.", "sql": sql}
        
    try:
        df = pd.read_sql_query(sql, con=engine)
        return {"data": df.to_dict(orient="records"), "sql": sql}
    except Exception as e:
        return {"error": str(e), "sql": sql}

def generate_insights(question: str, query_results: dict, api_key: str) -> str:
    if "error" in query_results:
        return f"Failed to execute query: {query_results['error']}"
        
    if not query_results["data"]:
        return "The query returned no results."
        
    genai.configure(api_key=api_key)
    model = genai.GenerativeModel('gemini-1.5-pro')
    
    prompt = f"""
You are a business analyst.
The user asked: "{question}"
The database returned these results:
{query_results['data'][:50]} # Limiting to top 50 records for context

Summarize these results for a business user in a short, insightful way. Do not mention the raw SQL or data structures.
"""
    response = model.generate_content(prompt)
    return response.text
