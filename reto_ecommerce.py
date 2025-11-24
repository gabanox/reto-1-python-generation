# Reto 1 - Mini Ecommerce BI
# Comentarios en español / Explicaciones internas en inglés

# Datos iniciales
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

# Accesos directos para mejorar legibilidad
# English: Assigning references to avoid repeated indexing and
# make the code easier to maintain without using loops.

p1, p2, p3, p4, p5 = productos
v101, v102, v103, v104, v105 = ventas

# 1. Mensaje de bienvenida
# English: Tuple contains fixed store metadata positions.

print(f"\nBienvenido a {tienda_info[0]} en {tienda_info[1]} ({tienda_info[2]})\n\n")


# 2. Cantidad total de productos
# English: len() is the optimal built-in for measuring collection size.

print(f"\nTotal de productos:", len(productos),"\n")

# 3. Calcular precio final con descuento (sin loops)
# English: Use price * (1 - discount) for clarity and fewer operations.

precio1 = p1["precio"] * (1 - p1["descuento"])
precio2 = p2["precio"] * (1 - p2["descuento"])
precio3 = p3["precio"] * (1 - p3["descuento"])
precio4 = p4["precio"] * (1 - p4["descuento"])
precio5 = p5["precio"] * (1 - p5["descuento"])

print(p1["nombre"], "-> $", f"{precio1:,.0f}")
print(p2["nombre"], "-> $", f"{precio2:,.0f}")
print(p3["nombre"], "-> $", f"{precio3:,.0f}")
print(p4["nombre"], "-> $", f"{precio4:,.0f}")
print(p5["nombre"], "-> $", f"{precio5:,.0f}")

# 4. Calcular total de cada venta (sin loops)
# English: Manual mapping since loops are not allowed.

v101_total = precio1 * v101["cantidad"]   # Product 1
v102_total = precio2 * v102["cantidad"]   # Product 2
v103_total = precio4 * v103["cantidad"]   # Product 4
v104_total = precio2 * v104["cantidad"]   # Product 2 again
v105_total = precio5 * v105["cantidad"]   # Product 5

print(f"\nVenta 101: {v101['cliente']} compró {v101['cantidad']} {p1['nombre']} y pagó ${v101_total:,.0f}")
print(f"Venta 102: {v102['cliente']} compró {v102['cantidad']} {p2['nombre']} y pagó ${v102_total:,.0f}")
print(f"Venta 103: {v103['cliente']} compró {v103['cantidad']} {p4['nombre']} y pagó ${v103_total:,.0f}")
print(f"Venta 104: {v104['cliente']} compró {v104['cantidad']} {p2['nombre']} y pagó ${v104_total:,.0f}")
print(f"Venta 105: {v105['cliente']} compró {v105['cantidad']} {p5['nombre']} y pagó ${v105_total:,.0f}")

# 5. Cálculo de ingreso total (sin loops)
# English: Explicit sum of all totals since iteration is not permitted.

ingreso_total = v101_total + v102_total + v103_total + v104_total + v105_total

print("\nIngreso total: $", f"{ingreso_total:,.0f}")

# EXPLICACIÓN FINAL
#
# • No usa loops (for, while)
# • No usa condicionales (if)
# • No define funciones
# • Solo utiliza variables, listas, diccionarios, tuplas y operaciones básicas
#
# ESTRATEGIA UTILIZADA:
# 1. Se crearon accesos directos (p1, p2, …) para evitar repeticiones.
#    Esto mejora la eficiencia y deja el código más limpio.
#
# 2. Se calculó el precio final de cada producto manualmente,
#    usando la fórmula precio * (1 - descuento), que es más eficiente
#    que restar dos operaciones separadas.
#
# 3. Cada venta se relacionó manualmente con su producto,
#    respetando la regla de no usar loops.
#
# 4. El ingreso total se obtuvo sumando explícitamente
#    cada total individual.
#
# 5. Está optimizado dentro de las restricciones.
