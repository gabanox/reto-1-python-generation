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

print(f"Bienvenido a {tienda_info[0]} en {tienda_info[1]} - {tienda_info[2]}")
print()
cantidad_productos = len(productos)
print(f"Número total de productos disponibles: {cantidad_productos}")
print()
precio_final_producto1 = productos[0]["precio"] * (1 - productos[0]["descuento"])
print(f"Precio final del '{productos[0]['nombre']}' después del descuento: ${precio_final_producto1:.2f}")
precio_final_producto2 = productos[1]["precio"] * (1 - productos[1]["descuento"])
print(f"Precio final del '{productos[1]['nombre']}' después del descuento: ${precio_final_producto2:.2f}")
precio_final_producto3 = productos[2]["precio"] * (1 - productos[2]["descuento"])
print(f"Precio final del '{productos[2]['nombre']}' después del descuento: ${precio_final_producto3:.2f}")
precio_final_producto4 = productos[3]["precio"] * (1 - productos[3]["descuento"])
print(f"Precio final del '{productos[3]['nombre']}' después del descuento: ${precio_final_producto4:.2f}")
precio_final_producto5 = productos[4]["precio"] * (1 - productos[4]["descuento"])
print(f"Precio final del '{productos[4]['nombre']}' después del descuento: ${precio_final_producto5:.2f}")
print()
venta_101 = f"Ana compró {ventas[0]["cantidad"]} {productos[0]['nombre']} y pagó ${precio_final_producto1:.2f}"
print(venta_101)
venta_102 = f"Luis compró {ventas[1]['cantidad']} {productos[1]['nombre']} y pagó ${precio_final_producto2 * ventas[1]['cantidad']:.2f}"
print(venta_102)
venta_103 = f"Sofía compró {ventas[2]['cantidad']} {productos[3]['nombre']} y pagó ${precio_final_producto4:.2f}"
print(venta_103)
venta_104 = f"Carlos compró {ventas[3]['cantidad']} {productos[1]['nombre']} y pagó ${precio_final_producto2 * ventas[3]['cantidad']:.2f}"
print(venta_104)
venta_105 = f"Ana compró {ventas[4]['cantidad']} {productos[4]['nombre']} y pagó ${precio_final_producto5 * ventas[4]['cantidad']:.2f}"
print(venta_105)

print("\nResumen de ventas:")
ingreso_total = precio_final_producto1 + (precio_final_producto2 * ventas[1]["cantidad"]) + precio_final_producto4 + precio_final_producto2 * ventas[3]["cantidad"] + precio_final_producto5 * ventas[4]["cantidad"]
print(f"Ingreso total generado por las ventas: ${ingreso_total:.2f}")




