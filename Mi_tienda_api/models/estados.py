from pydantic import BaseModel, Field

class Estado(BaseModel):
    # El nombre del estado (ej. 'Activo', 'Inactivo', 'Pendiente')
    nombre_estado: str = Field(..., min_length=1)
    # El ID es UUID generado por la base de datos
    id_estado: str | None = None

class ActualizarEstado(BaseModel):
    nombre_estado: str | None = None