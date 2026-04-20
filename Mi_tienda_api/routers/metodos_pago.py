from fastapi import APIRouter, HTTPException
from database import supabase
from models.metodos_pago import MetodoPago, ActualizarMetodoPago

router = APIRouter(
    prefix="/api/metodos-pago",
    tags=["Métodos de Pago"]
)

@router.get("/")
async def obtener_metodos_pago():
    """Lista los métodos de pago y muestra el nombre de su estado."""
    try:
        # Traemos el método y el nombre del estado asociado
        response = supabase.table("metodos_pago")\
            .select("id_metodo_pago, metodo_pago, id_estado, estados(nombre_estado)")\
            .execute()
        return {"status": "success", "data": response.data}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/")
async def crear_metodo_pago(metodo: MetodoPago):
    try:
        datos = metodo.model_dump(exclude_none=True)
        response = supabase.table("metodos_pago").insert(datos).execute()
        return {"status": "success", "data": response.data}
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.patch("/{id_metodo}")
async def actualizar_metodo_pago(id_metodo: str, datos: ActualizarMetodoPago):
    try:
        campos = datos.model_dump(exclude_unset=True, exclude_none=True)
        response = supabase.table("metodos_pago")\
            .update(campos).eq("id_metodo_pago", id_metodo).execute()
        return {"status": "success", "data": response.data}
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))