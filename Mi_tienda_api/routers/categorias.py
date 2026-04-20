from fastapi import APIRouter, HTTPException
from database import supabase
from models.categorias import Categoria, ActualizarCategoria

router = APIRouter(
    prefix="/api/categorias",
    tags=["Categorías"]
)

@router.get("/")
async def obtener_categorias():
    """Trae la lista completa de categorías del inventario."""
    try:
        response = supabase.table("categorias").select("*").execute()
        return {"status": "success", "data": response.data}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/")
async def crear_categoria(categoria: Categoria):
    """Registra una nueva categoría."""
    try:
        # Convertimos el modelo a un diccionario para Supabase
        datos = categoria.model_dump(exclude_none=True)
        response = supabase.table("categorias").insert(datos).execute()
        return {"status": "success", "data": response.data}
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.patch("/{id_categoria}")
async def actualizar_categoria(id_categoria: str, datos: ActualizarCategoria):
    """Modifica el nombre o descripción de una categoría existente."""
    try:
        campos = datos.model_dump(exclude_unset=True, exclude_none=True)
        response = supabase.table("categorias").update(campos).eq("id_categoria", id_categoria).execute()
        if not response.data:
            raise HTTPException(status_code=404, detail="Categoría no encontrada")
        return {"status": "success", "data": response.data}
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))