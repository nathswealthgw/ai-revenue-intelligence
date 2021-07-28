from pydantic import BaseModel, Field


class PredictionRequest(BaseModel):
    lead_score: float = Field(ge=0, le=100)
    engagement_level: float = Field(ge=0, le=1)
    deal_size: float = Field(gt=0)
    touchpoints_last_30d: int = Field(ge=0)
    response_time_hours: float = Field(ge=0)
    meetings_booked: int = Field(ge=0)


class PredictionResponse(BaseModel):
    close_probability: float
    churn_risk: float
    next_best_action: str
    shap_values: dict[str, float]
