from pydantic import BaseModel, Field

class MetodoPago(BaseModel):
    metodo_pago: str = Field(..., min_length=1)
    id_estado: str  # UUID que viene de la tabla 'estados'
    id_metodo_pago: str | None = None

class ActualizarMetodoPago(BaseModel):
    metodo_pago: str | None = None
    id_estado: str | None = None