from pydantic import BaseModel, Field

class DetalleVenta(BaseModel):
    id_venta: str  # UUID de la factura general
    id_producto: str  # UUID del producto vendido
    cantidad: int = Field(..., gt=0)  # Debe ser mayor a 0
    precio_unitario: float = Field(..., gt=0)
    id_detalle: str | None = None  # Generado por la base de datos

class ActualizarDetalle(BaseModel):
    # Por si necesitas corregir una cantidad o precio manualmente
    cantidad: int | None = None
    precio_unitario: float | None = None