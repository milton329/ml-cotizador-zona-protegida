from pydantic import BaseModel, Field


class CotizacionInput(BaseModel):
    departamento: int
    municipio: int
    barrio: int
    area_sede: int
    actividad_economica: int
    categoria_economica: int
    personal_administrativo: int = Field(ge=0)
    personal_flotante: int = Field(ge=0)
    personal_operativo: int = Field(ge=0)
    turnos: int = Field(ge=0, le=3)
    nivel_riesgo_arl: int = Field(ge=0, le=5)
    pct_cumplimiento_sst: float = Field(ge=0.0, le=100.0)
    tiene_brigada: int
    tipo_cotizacion: int
    tiene_sedes: int
    num_sedes: int = Field(ge=0)
    numero_sede: int = Field(ge=0)


class CotizacionOutput(BaseModel):
    valor_cotizado: float
    valor_formateado: str
