
from pydantic import BaseModel, Field


class HouseFeatures(BaseModel):
    area_sqft: float = Field(gt=0, le=10000)
    bedrooms: int = Field(ge=1, le=10)
    age_years: int = Field(ge=0, le=100)


class PredictionResponse(BaseModel):
    predicted_price: float
    model_version: str
    currency: str = "INR"
