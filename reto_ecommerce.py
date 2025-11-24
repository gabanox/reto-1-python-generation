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

nombre_tienda = tienda_info[0]
ciudad_tienda = tienda_info[1]
anio_tienda = tienda_info[2]



print(f"Bienvendido a {nombre_tienda} en {ciudad_tienda} {anio_tienda} ")

total_productos = len(productos)
print("Total de productos:", total_productos)

producto1 = productos[0]
precio = producto1["precio"]
precio_descuento = producto1["descuento"]
p1_precio_final = precio - (precio * precio_descuento)
print(f"{producto1['nombre']} → ${p1_precio_final}")

producto2 = productos[1]
precio = producto2["precio"]
precio_descuento = producto2["descuento"]
p2_precio_final = precio - (precio * precio_descuento)
print(f"{producto2['nombre']} → ${p2_precio_final}")

producto3 = productos[2]
precio = producto3["precio"]
precio_descuento = producto3["descuento"]
p3_precio_final = precio - (precio * precio_descuento)
print(f"{producto3['nombre']} → ${p3_precio_final}")

producto4 = productos[3]
precio = producto4["precio"]
precio_descuento = producto4["descuento"]
p4_precio_final = precio - (precio * precio_descuento)
print(f"{producto4['nombre']} → ${p4_precio_final}")

producto5 = productos[4]
precio = producto5["precio"]
precio_descuento = producto5["descuento"]
p5_precio_final = precio - (precio * precio_descuento)
print(f"{producto5['nombre']} → ${p5_precio_final}")

#4

v101 = ventas[0]
v101_cantidad = v101["cantidad"]
v101_cliente = v101["cliente"]
v101_total = p1_precio_final * v101_cantidad
print(f"Venta {v101['venta_id']}: {v101_cliente} compró {v101_cantidad} {producto1['nombre']} y pagó {v101_total}")

v102 = ventas[1]
v102_cantidad = v102["cantidad"]
v102_cliente = v102["cliente"]
v102_total = p2_precio_final * v102_cantidad
print(f"Venta {v102['venta_id']}: {v102_cliente} compró {v102_cantidad} {producto2['nombre']} y pagó {v102_total}")

v103 = ventas[2]
v103_cantidad = v103["cantidad"]
v103_cliente = v103["cliente"]
v103_total = p4_precio_final * v103_cantidad
print(f"Venta {v103['venta_id']}: {v103_cliente} compró {v103_cantidad} {producto4['nombre']} y pagó {v103_total}")

v104 = ventas[3]
v104_cantidad = v104["cantidad"]
v104_cliente = v104["cliente"]
v104_total = p2_precio_final * v104_cantidad
print(f"Venta {v104['venta_id']}: {v104_cliente} compró {v104_cantidad} {producto2['nombre']} y pagó {v104_total}")

v105 = ventas[4]
v105_cantidad = v105["cantidad"]
v105_cliente = v105["cliente"]
v105_total = p5_precio_final * v105_cantidad
print(f"Venta {v105['venta_id']}: {v105_cliente} compró {v105_cantidad} {producto5['nombre']} y pagó {v105_total}")

#5
ingreso_total = v101_total + v102_total + v103_total + v104_total + v105_total
print("Ingreso total:", ingreso_total)