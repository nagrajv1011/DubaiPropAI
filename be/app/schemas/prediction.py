from pydantic import BaseModel

class InvestmentInput(BaseModel):
    area: str
    property_type: str
    size_sqft: float
    bedrooms: int

class InvestmentPrediction(BaseModel):
    predicted_price_aed: float
    rental_yield_percent: float
    roi_5yr_percent: float