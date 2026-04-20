from fastapi import APIRouter, HTTPException
from database import supabase
from models.ventas import Venta

router = APIRouter(
    prefix="/api/ventas",
    tags=["Ventas"]
)

@router.get("/")
async def obtener_ventas():
    """Obtiene el historial de todas las ventas con el nombre del cliente."""
    try:
        response = supabase.table("ventas")\
            .select("*, clientes(nombre), metodos_pago(metodo_pago)")\
            .order("fecha_hora", desc=True).execute()
        return {"status": "success", "data": response.data}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/")
async def registrar_venta(venta: Venta):
    """Procesa una venta completa y actualiza el stock mediante una función RPC en Supabase."""
    try:
        payload = {
            "p_id_cliente": venta.id_cliente,
            "p_monto_total": venta.monto_total,
            "p_id_metodo_pago": venta.id_metodo_pago,
            "p_productos": [p.model_dump() for p in venta.productos]
        }
        response = supabase.rpc("procesar_venta", payload).execute()
        return {"status": "success", "id_venta": response.data}
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Error en transacción: {str(e)}")

@router.get("/{id_venta}/detalles")
async def obtener_detalles_venta(id_venta: str):
    """Consulta los productos específicos incluidos en una factura."""
    try:
        response = supabase.table("detalle_venta")\
            .select("*, productos(nombre, sku)")\
            .eq("id_venta", id_venta).execute()
        return {"status": "success", "data": response.data}
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))