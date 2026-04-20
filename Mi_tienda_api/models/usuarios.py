from pydantic import BaseModel, Field

class Usuario(BaseModel):
    email: str = Field(..., min_length=5)
    id_rol: str  # UUID del rol asignado
    activo: bool = True
    id_usuario: str | None = None # Normalmente lo genera Supabase Auth

class ActualizarUsuario(BaseModel):
    id_rol: str | None = None
    activo: bool | None = None