from fastapi import APIRouter, HTTPException
from database import supabase
from models.detalle_venta import DetalleVenta, ActualizarDetalle

# ESTA VARIABLE ES LA QUE BUSCA EL ERROR:
router = APIRouter(
    prefix="/api/detalles-ventas",
    tags=["Detalle de Ventas"]
)

@router.get("/")
async def obtener_todos_los_detalles():
    try:
        response = supabase.table("detalle_venta").select("*, productos(nombre, sku)").execute()
        return {"status": "success", "data": response.data}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))