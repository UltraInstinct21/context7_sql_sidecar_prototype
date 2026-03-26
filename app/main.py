from fastapi import FastAPI
from app.routes import router
from dotenv import load_dotenv
load_dotenv()
app = FastAPI(title="Context7 SQL Sidecar Prototype")
app.include_router(router)