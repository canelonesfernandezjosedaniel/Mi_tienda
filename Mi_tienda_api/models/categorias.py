from pydantic import BaseModel, Field

class Categoria(BaseModel):
    # El nombre es obligatorio y debe tener al menos 1 carácter
    nombre: str = Field(..., min_length=1)
    # La descripción es opcional
    descripcion: str | None = None
    # El ID es manejado por Supabase (UUID), pero lo incluimos como opcional para las respuestas
    id_categoria: str | None = None

class ActualizarCategoria(BaseModel):
    # En una actualización, todos los campos son opcionales
    nombre: str | None = None
    descripcion: str | None = None