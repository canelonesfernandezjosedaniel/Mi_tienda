from fastapi import APIRouter, HTTPException
from database import supabase
from models.usuarios import Usuario, ActualizarUsuario

router = APIRouter(
    prefix="/api/usuarios",
    tags=["Usuarios"]
)

@router.get("/")
async def obtener_usuarios():
    """Lista todos los usuarios, su estado activo y el nombre de su rol."""
    try:
        response = supabase.table("usuarios").select("id_usuario, email, activo, id_rol, roles(nombre_rol)").execute()
        return {"status": "success", "data": response.data}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/")
async def crear_usuario(usuario: Usuario):
    """
    Registra un usuario en la tabla pública. 
    Nota: En un flujo real con Supabase, primero se crea en Auth y luego aquí.
    """
    try:
        datos = usuario.model_dump(exclude_none=True)
        response = supabase.table("usuarios").insert(datos).execute()
        return {"status": "success", "data": response.data}
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.patch("/{id_usuario}")
async def actualizar_usuario(id_usuario: str, datos: ActualizarUsuario):
    """Actualiza el rol o el estado (activo/inactivo) de un usuario."""
    try:
        campos = datos.model_dump(exclude_unset=True, exclude_none=True)
        response = supabase.table("usuarios").update(campos).eq("id_usuario", id_usuario).execute()
        if not response.data:
            raise HTTPException(status_code=404, detail="Usuario no encontrado")
        return {"status": "success", "data": response.data}
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))