from fastapi import APIRouter, HTTPException
from database import supabase
from models.roles import Rol, ActualizarRol

router = APIRouter(
    prefix="/api/roles",
    tags=["Roles"]
)

@router.get("/")
async def obtener_roles():
    """Lista todos los roles disponibles en el sistema."""
    try:
        response = supabase.table("roles").select("*").execute()
        return {"status": "success", "data": response.data}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/")
async def crear_rol(rol: Rol):
    """Registra un nuevo tipo de rol."""
    try:
        datos = rol.model_dump(exclude_none=True)
        response = supabase.table("roles").insert(datos).execute()
        return {"status": "success", "data": response.data}
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.delete("/{id_rol}")
async def eliminar_rol(id_rol: str):
    """Elimina un rol por su ID."""
    try:
        response = supabase.table("roles").delete().eq("id", id_rol).execute()
        return {"status": "success", "message": "Rol eliminado correctamente"}
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))