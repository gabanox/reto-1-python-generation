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

# Ejercicio 1
# Usa la tupla tienda_info para imprimir:
#Bienvenido a TechieStore en Santiago (2025)

print(f"Bienvenido a {tienda_info[0]} en {tienda_info[1]} ({tienda_info[2]})")

# Ejercicio 2
# Usa len(productos) para mostrar:  
# Total de productos: 5

print("total de productos: ",len(productos))

# Ejercicio 3
# Para cada producto (a mano, uno por uno), calcula:
# precio_final = precio - (precio * descuento)
# Y muestra:
# Laptop Pro 14 → $22500.0
# Mouse Gamer X → $1020.0


precio_final1 = productos[0]["precio"] - (productos[0]["precio"] * productos[0]["descuento"])
precio_final2 = productos[1]["precio"] - (productos[1]["precio"] * productos[1]["descuento"])
precio_final3 = productos[2]["precio"] - (productos[2]["precio"] * productos[2]["descuento"])
precio_final4 = productos[3]["precio"] - (productos[3]["precio"] * productos[3]["descuento"])
precio_final5 = productos[4]["precio"] - (productos[4]["precio"] * productos[4]["descuento"])

print(productos[0]["nombre"], "$", precio_final1)
print(productos[1]["nombre"], "$", precio_final2)
print(productos[2]["nombre"], "$", precio_final3)
print(productos[3]["nombre"], "$", precio_final4)
print(productos[4]["nombre"], "$", precio_final5)

#Para cada venta:
#Identifica el producto correspondiente\
#Usa el precio final calculado\
#Multiplica por la cantidad
#Ejemplo para la venta 101:
#Venta 101: Ana compró 1 Laptop Pro 14 y pagó 22500.0

total_101 = precio_final1 * ventas[0]["cantidad"]
print("Venta 101:", ventas[0]["cliente"], "compró", ventas[0]["cantidad"], productos[0]["nombre"], "y pagó", total_101)

total_102 = precio_final2 * ventas[1]["cantidad"]
print("Venta 102:", ventas[1]["cliente"], "compró", ventas[1]["cantidad"], productos[1]["nombre"], "y pagó", total_102)

total_103 = precio_final4 * ventas[2]["cantidad"]
print("Venta 103:", ventas[2]["cliente"], "compró", ventas[2]["cantidad"], productos[3]["nombre"], "y pagó", total_103)

total_104 = precio_final2 * ventas[3]["cantidad"]
print("Venta 104:", ventas[3]["cliente"], "compró", ventas[3]["cantidad"], productos[1]["nombre"], "y pagó", total_104)

total_105 = precio_final5 * ventas[4]["cantidad"]
print("Venta 105:", ventas[4]["cliente"], "compró", ventas[4]["cantidad"], productos[4]["nombre"], "y pagó", total_105)


#Ingreso total de la tienda
# Suma manualmente:
# ingreso_total = total_venta_101 + total_venta_102 + ...
# Luego imprime:
# Ingreso total: XXXXX

ingreso_total = total_101 + total_102 + total_103 + total_104 + total_105
print("Ingreso total:", ingreso_total)

#Patricia Salas 