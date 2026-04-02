from fastapi import FastAPI
import time

from models import QueryRequest
from nlp_to_sql import generate_sql
from db import run_query
from stats import stats, update_stats

app = FastAPI(title="EdTech NLP2SQL API")

@app.get("/")
def home():
    return {"message": "API Running 🚀"}

@app.post("/query")
def query(req: QueryRequest):
    start = time.time()

    sql = generate_sql(req.question)
    result = run_query(sql)

    exec_time = time.time() - start

    update_stats(req.question, sql, exec_time)

    return {
        "question": req.question,
        "sql": sql.strip(),
        "result": result,
        "execution_time": round(exec_time, 4)
    }

@app.get("/stats")
def get_stats():
    return stats