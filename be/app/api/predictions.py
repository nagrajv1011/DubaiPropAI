from fastapi import APIRouter
from app.schemas.prediction import InvestmentInput
from app.ml.inferance import predict_investment

router = APIRouter()

@router.post("/")
def predict(input_data: InvestmentInput):
    return predict_investment(input_data)
