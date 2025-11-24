productos = [
    {"id": 1, "nombre": "Laptop Pro 14", "categoria": "Computo", "precio": 25000, "descuento": 0.10, "stock": 5},
    {"id": 2, "nombre": "Mouse Gamer X", "categoria": "Accesorios", "precio": 1200, "descuento": 0.15, "stock": 20},
    {"id": 3, "nombre": "Teclado Mecánico K1", "categoria": "Accesorios", "precio": 2200, "descuento": 0.05, "stock": 10},
    {"id": 4, "nombre": "Monitor 27'' 4K", "categoria": "Computo", "precio": 8000, "descuento": 0.20, "stock": 7},
    {"id": 5, "nombre": "Audífonos Bluetooth Z", "categoria": "Audio", "precio": 1500, "descuento": 0.0, "stock": 15},
]

ventas = [
    {"venta_id": 1, "producto_id": 1, "cantidad": 1, "cliente": "Juan"},
    {"venta_id": 2, "producto_id": 2, "cantidad": 2, "cliente": "Seba"},
    {"venta_id": 3, "producto_id": 4, "cantidad": 1, "cliente": "Sofía"},
    {"venta_id": 4, "producto_id": 2, "cantidad": 1, "cliente": "Kevin"},
    {"venta_id": 5, "producto_id": 5, "cantidad": 3, "cliente": "Ana"},
]

tienda_info = ("TiendaSeba", "Valparaiso", 2025)

print(f"Bienvenido a {tienda_info[0]} en {tienda_info[1]} ({tienda_info[2]})")
print(f"Total de productos: {len(productos)}")

# Laptop
prod_0 = productos[0]
precio_final_0 = prod_0["precio"] - (prod_0["precio"] * prod_0["descuento"])
print(f"{prod_0['nombre']} -> ${precio_final_0}")

# Mouse
prod_1 = productos[1]
precio_final_1 = prod_1["precio"] - (prod_1["precio"] * prod_1["descuento"])
print(f"{prod_1['nombre']} -> ${precio_final_1}")

# Teclado
prod_2 = productos[2]
precio_final_2 = prod_2["precio"] - (prod_2["precio"] * prod_2["descuento"])
print(f"{prod_2['nombre']} -> ${precio_final_2}")

# Monitor
prod_3 = productos[3]
precio_final_3 = prod_3["precio"] - (prod_3["precio"] * prod_3["descuento"])
print(f"{prod_3['nombre']} -> ${precio_final_3}")

# Audifonos
prod_4 = productos[4]
precio_final_4 = prod_4["precio"] - (prod_4["precio"] * prod_4["descuento"])
print(f"{prod_4['nombre']} -> ${precio_final_4}")
print("-" * 50)

# Ventas
venta_0 = ventas[0]
total_venta_0 = venta_0["cantidad"] * precio_final_0
print(f"Venta {venta_0['venta_id']}: {venta_0['cliente']} compró {venta_0['cantidad']} {prod_0['nombre']} y pagó ${total_venta_0}")
venta_1 = ventas[1]
total_venta_1 = venta_1["cantidad"] * precio_final_1
print(f"Venta {venta_1['venta_id']}: {venta_1['cliente']} compró {venta_1['cantidad']} {prod_1['nombre']} y pagó ${total_venta_1}")
venta_2 = ventas[2]
total_venta_2 = venta_2["cantidad"] * precio_final_3
print(f"Venta {venta_2['venta_id']}: {venta_2['cliente']} compró {venta_2['cantidad']} {prod_3['nombre']} y pagó ${total_venta_2}")
venta_3 = ventas[3]
total_venta_3 = venta_3["cantidad"] * precio_final_1
print(f"Venta {venta_3['venta_id']}: {venta_3['cliente']} compró {venta_3['cantidad']} {prod_1['nombre']} y pagó ${total_venta_3}")
venta_4 = ventas[4]
total_venta_4 = venta_4["cantidad"] * precio_final_4
print(f"Venta {venta_4['venta_id']}: {venta_4['cliente']} compró {venta_4['cantidad']} {prod_4['nombre']} y pagó ${total_venta_4}")
print("-" * 50)

# Ingreso total
ingreso_total = total_venta_0 + total_venta_1 + total_venta_2 + total_venta_3 + total_venta_4
print(f"Ingreso total: ${ingreso_total}")