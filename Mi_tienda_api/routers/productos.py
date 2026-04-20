from fastapi import APIRouter, HTTPException
from database import supabase  # Importamos la conexión del Paso 2
from models.productos import Producto, ActualizarProducto  # Importamos las reglas del Paso 3

# Creamos el "mini-programa" de productos
router = APIRouter(
    prefix="/api/productos",
    tags=["Inventario"]
)

@router.get("/")
async def obtener_productos():
    try:
        response = supabase.table("productos").select("*, categorias(nombre), proveedores(nombre)").execute()
        return {"status": "success", "data": response.data}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/{sku}")
async def obtener_producto_por_sku(sku: str):
    try:
        response = supabase.table("productos").select("*, categorias(nombre), proveedores(*)").eq("sku", sku.upper()).maybe_single().execute()
        if not response.data:
            raise HTTPException(status_code=404, detail="Producto no encontrado")
        return {"status": "success", "data": response.data}
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.post("/")
async def crear_producto(producto: Producto):
    try:
        datos = producto.model_dump(exclude_none=True)
        datos["sku"] = datos["sku"].upper()
        response = supabase.table("productos").insert(datos).execute()
        return {"status": "success", "message": "Producto creado", "data": response.data}
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.delete("/{sku}")
async def eliminar_producto(sku: str):
    try:
        response = supabase.table("productos").delete().eq("sku", sku.upper()).execute()
        if not response.data:
            raise HTTPException(status_code=404, detail="SKU no encontrado")
        return {"status": "success", "message": "Producto eliminado"}
    except Exception as e:
        raise HTTPException(status_code=400, detail="No se puede eliminar: tiene ventas asociadas.")