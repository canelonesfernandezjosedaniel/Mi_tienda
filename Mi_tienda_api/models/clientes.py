from pydantic import BaseModel, Field

class Cliente(BaseModel):
    nombre: str = Field(..., min_length=1)
    id_usuario: str  # Relación con la tabla usuarios
    direccion: str | None = None
    telefono: str | None = None
    id_cliente: str | None = None

class ActualizarCliente(BaseModel):
    nombre: str | None = None
    direccion: str | None = None
    telefono: str | None = None