from pydantic import BaseModel, Field

class Rol(BaseModel):
    # El nombre del rol es obligatorio
    nombre_rol: str = Field(..., min_length=1)
    # El id es opcional al crear porque lo genera Supabase (UUID)
    id: str | None = None

class ActualizarRol(BaseModel):
    nombre_rol: str | None = None