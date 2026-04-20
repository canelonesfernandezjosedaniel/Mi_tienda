import typing
from pydantic import BaseModel, Field

class Producto(BaseModel):
    TABLE_NAME: typing.ClassVar[str] = "productos"
    nombre: str = Field(..., min_length=1)
    precio_venta: float = Field(..., gt=0)
    stock_total: int = Field(..., ge=0)
    sku: str = Field(..., min_length=1)
    descripcion: str | None = None
    marca: str | None = None
    codigo_barras: str | None = None
    stock_venta: int | None = 0
    stock_vendido: int | None = 0
    id_categoria: str | None = None
    id_proveedor: str | None = None
    id_producto: str | None = None

class ActualizarProducto(BaseModel):
    nombre: str | None = None
    precio_venta: float | None = Field(None, gt=0)
    stock_total: int | None = Field(None, ge=0)
    marca: str | None = None
    id_categoria: str | None = None
    id_proveedor: str | None = None