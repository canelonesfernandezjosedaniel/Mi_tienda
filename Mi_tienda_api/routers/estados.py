from fastapi import APIRouter, HTTPException
from database import supabase
from models.estados import Estado, ActualizarEstado

router = APIRouter(
    prefix="/api/estados",
    tags=["Estados"]
)

@router.get("/")
async def obtener_estados():
    """Trae la lista de todos los estados configurados."""
    try:
        response = supabase.table("estados").select("*").execute()
        return {"status": "success", "data": response.data}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/")
async def crear_estado(estado: Estado):
    """Crea un nuevo estado (ej. Suspendido)."""
    try:
        datos = estado.model_dump(exclude_none=True)
        response = supabase.table("estados").insert(datos).execute()
        return {"status": "success", "data": response.data}
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.patch("/{id_estado}")
async def actualizar_estado(id_estado: str, datos: ActualizarEstado):
    """Permite renombrar un estado existente."""
    try:
        campos = datos.model_dump(exclude_unset=True, exclude_none=True)
        response = supabase.table("estados")\
            .update(campos).eq("id_estado", id_estado).execute()
        return {"status": "success", "data": response.data}
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))