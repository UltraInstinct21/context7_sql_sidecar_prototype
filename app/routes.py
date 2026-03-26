from fastapi import APIRouter
from app.schemas import QueryRequest
from app.services.context7 import fetch_docs
from app.services.prompt_builder import build_prompt
from app.services.llm import generate_sql
from app.services.validator import validate_sql
router = APIRouter()
@router.post("/generate")
def generate(req: QueryRequest):
    docs = fetch_docs(req.query, req.pg_version)
    prompt = build_prompt(req.query, docs)
    sql = generate_sql(prompt)
    valid, msg = validate_sql(sql)
    return {"sql": sql, "docs_used": docs[:200], "valid": valid, "message": msg}
@router.post("/compare")
def compare(req: QueryRequest):
    # Without Context7
    sql_plain = generate_sql(f"Write a PostgreSQL query for: {req.query}")
    # With Context7
    docs = fetch_docs(req.query, req.pg_version)
    prompt = build_prompt(req.query, docs)
    sql_grounded = generate_sql(prompt)
    return {
        "without_context7": sql_plain,
        "with_context7": sql_grounded,
        "docs_injected": docs[:300]
    }