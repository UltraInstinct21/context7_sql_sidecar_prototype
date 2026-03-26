from pydantic import BaseModel
class QueryRequest(BaseModel):
    query: str
    pg_version: str = "18"
    
class QueryResponse(BaseModel):
    sql: str
    docs_used: str
    valid: bool
    message: str