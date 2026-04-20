from fastapi import FastAPI
from routers import (
    productos, clientes, usuarios, 
    ventas, categorias, detalle_venta, 
    metodos_pago, estados, roles # <--- Agregamos roles
)

app = FastAPI(
    title="API Tienda Fix 3.14",
    version="1.0.0"
)

# Registro de rutas en orden
app.include_router(productos.router)
app.include_router(clientes.router)
app.include_router(usuarios.router)
app.include_router(ventas.router)
app.include_router(categorias.router)
app.include_router(detalle_venta.router)
app.include_router(metodos_pago.router)
app.include_router(estados.router)
app.include_router(roles.router) # <--- Nueva línea