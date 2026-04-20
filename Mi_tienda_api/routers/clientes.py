from fastapi import APIRouter, HTTPException
from database import supabase
from models.clientes import Cliente, ActualizarCliente

router = APIRouter(
    prefix="/api/clientes",
    tags=["Clientes"]
)

@router.get("/")
async def obtener_clientes():
    """Lista todos los clientes con su email de usuario asociado."""
    try:
        # Hacemos un join con usuarios para traer el email
        response = supabase.table("clientes").select("*, usuarios(email)").execute()
        return {"status": "success", "data": response.data}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/")
async def crear_cliente(cliente: Cliente):
    """Registra un nuevo perfil de cliente."""
    try:
        datos = cliente.model_dump(exclude_none=True)
        response = supabase.table("clientes").insert(datos).execute()
        return {"status": "success", "data": response.data}
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.patch("/{id_cliente}")
async def actualizar_cliente(id_cliente: str, datos: ActualizarCliente):
    """Actualiza la información de un cliente específico."""
    try:
        campos = datos.model_dump(exclude_unset=True, exclude_none=True)
        response = supabase.table("clientes").update(campos).eq("id_cliente", id_cliente).execute()
        if not response.data:
            raise HTTPException(status_code=404, detail="Cliente no encontrado")
        return {"status": "success", "data": response.data}
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))