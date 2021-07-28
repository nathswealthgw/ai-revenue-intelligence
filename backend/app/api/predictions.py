from fastapi import APIRouter, Depends

from app.api.deps import get_current_user
from app.core.config import get_settings
from app.domain.models import User
from app.schemas.prediction import PredictionRequest, PredictionResponse
from app.services.model_service import ModelService

router = APIRouter(prefix="/predictions", tags=["predictions"])


@router.post("", response_model=PredictionResponse)
def predict(payload: PredictionRequest, _: User = Depends(get_current_user)) -> PredictionResponse:
    settings = get_settings()
    service = ModelService(settings.model_path, settings.shap_background_path)
    result = service.predict(payload.model_dump())
    return PredictionResponse(**result)
