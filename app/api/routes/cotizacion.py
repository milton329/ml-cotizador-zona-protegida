from fastapi import APIRouter, HTTPException

from app.schemas.cotizacion import CotizacionInput, CotizacionOutput
from app.services.predictor import predictor_service

router = APIRouter(tags=["cotizacion"])


@router.post("/cotizar", response_model=CotizacionOutput)
async def cotizar(data: CotizacionInput):
    try:
        valor = predictor_service.predict(data.model_dump())
        return CotizacionOutput(
            valor_cotizado=valor,
            valor_formateado=f"${valor:,.0f} COP/mes",
        )
    except Exception as exc:
        raise HTTPException(status_code=500, detail=str(exc)) from exc
