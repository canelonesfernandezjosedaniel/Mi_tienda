from pydantic import BaseModel, Field

class ProductoVenta(BaseModel):
    id_producto: str
    cantidad: int = Field(..., gt=0)
    precio_unitario: float = Field(..., gt=0)

class Venta(BaseModel):
    id_cliente: str
    monto_total: float = Field(..., gt=0)
    id_metodo_pago: str
    productos: list[ProductoVenta]  # Lista de los productos comprados
    