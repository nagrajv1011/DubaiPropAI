from fastapi import FastAPI
from app.api import health, predictions

app = FastAPI(
    title="DubaiPropAI",
    description="AI-powered real estate investment analytics for Dubai",
    version="0.1.0"
)

app.include_router(health.router)
# app.include_router(properties.router, prefix="/properties", tags=["Properties"])
app.include_router(predictions.router, prefix="/predict", tags=["Predictions"])
