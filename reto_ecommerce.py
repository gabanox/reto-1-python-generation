productos = [
    {"id": 1, "nombre": "Laptop Pro 14", "categoria": "Computo", "precio": 25000, "descuento": 0.10, "stock": 5},
    {"id": 2, "nombre": "Mouse Gamer X", "categoria": "Accesorios", "precio": 1200, "descuento": 0.15, "stock": 20},
    {"id": 3, "nombre": "Teclado Mecánico K1", "categoria": "Accesorios", "precio": 2200, "descuento": 0.05, "stock": 10},
    {"id": 4, "nombre": "Monitor 27'' 4K", "categoria": "Computo", "precio": 8000, "descuento": 0.20, "stock": 7},
    {"id": 5, "nombre": "Audífonos Bluetooth Z", "categoria": "Audio", "precio": 1500, "descuento": 0.0, "stock": 15},
]

ventas = [
    {"venta_id": 101, "producto_id": 1, "cantidad": 1, "cliente": "Ana"},
    {"venta_id": 102, "producto_id": 2, "cantidad": 2, "cliente": "Luis"},
    {"venta_id": 103, "producto_id": 4, "cantidad": 1, "cliente": "Sofía"},
    {"venta_id": 104, "producto_id": 2, "cantidad": 1, "cliente": "Carlos"},
    {"venta_id": 105, "producto_id": 5, "cantidad": 3, "cliente": "Ana"},
]

tienda_info = ("TechieStore", "Santiago", 2025)

# Funciones reciclables por ítem
def nombreProducto(productIndex):
    return productos[productIndex]["nombre"]

def precioFinal(productIndex): 
    return productos[productIndex]["precio"]-(productos[productIndex]["precio"]*productos[productIndex]["descuento"])

def idVenta(productIndex):
    return ventas[productIndex]["venta_id"]

def clienteVenta(productIndex):
    return ventas[productIndex]["cliente"]

def cantidadVenta(productIndex):
    return ventas[productIndex]["cantidad"]

def detalleVenta(productIndex):
    return f"Venta {idVenta(productIndex)}: {clienteVenta(productIndex)} compró {cantidadVenta(productIndex)} {nombreProducto(productIndex)} y pagó ${precioFinal(productIndex)*cantidadVenta(productIndex)}"

listaProductosDescuento = f"""
{nombreProducto(0)} -> ${precioFinal(0)}
{nombreProducto(1)} -> ${precioFinal(1)}
{nombreProducto(2)} -> ${precioFinal(2)}
{nombreProducto(3)} -> ${precioFinal(3)}
{nombreProducto(4)} -> ${precioFinal(4)}
"""
listaVentas = f"""
{detalleVenta(0)}
{detalleVenta(1)}
{detalleVenta(2)}
{detalleVenta(3)}
{detalleVenta(4)}
"""
ingresoTotal = (precioFinal(0)*cantidadVenta(0))+(precioFinal(1)*cantidadVenta(1))+(precioFinal(2)*cantidadVenta(2))+(precioFinal(3)*cantidadVenta(3))+(precioFinal(4)*cantidadVenta(4))

# Solución final:
print(f"""
¡Bienvenido a {tienda_info[0]} en {tienda_info[1]} ({tienda_info[2]})!

Total de productos: {len(productos)}

Precios finales con descuento aplicado: {listaProductosDescuento}

Ventas: {listaVentas}

Ingreso total: ${ingresoTotal}
""")