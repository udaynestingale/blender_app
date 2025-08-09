from fastapi import FastAPI
from app.api import router as api_router
import logging

app = FastAPI()

# Logging setup
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app.include_router(api_router)

@app.get("/health")
def health_check():
    return {"status": "ok"}
