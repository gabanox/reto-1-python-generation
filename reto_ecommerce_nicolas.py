"""
Este script intenta solucionar el problema propuesto en el archivo readme de este repositorio
Por: Nicolás Pérez
""" 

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

# Reto 1

print(f"Bienvenido a {tienda_info[0]} en {tienda_info[1]} (2025)")

# Reto 2

print(f'Total de productos: {len(productos)}')

# Reto 3

precio_final_laptop = productos[0]['precio'] - (productos[0]['precio'] * productos[0]['descuento'])
precio_final_mouse = productos[1]['precio'] - (productos[1]['precio'] * productos[1]['descuento'])
precio_final_teclado = productos[2]['precio'] - (productos[2]['precio'] * productos[2]['descuento'])
precio_final_monitor = productos[3]['precio'] - (productos[3]['precio'] * productos[3]['descuento'])
precio_final_audifonos = productos[4]['precio'] - (productos[4]['precio'] * productos[4]['descuento'])

print(f'Laptop Pro 14: ${precio_final_laptop}')
print(f'Mouse Gamer X: ${precio_final_mouse}')
print(f'Teclado Mecánico K1: ${precio_final_teclado}')
print(f'Monitor 27\'\' 4K: ${precio_final_monitor}')
print(f'Audífonos Bluetooth Z: ${precio_final_audifonos}')

# Reto 4

venta101 = precio_final_laptop * ventas[0]['cantidad']
venta102 = precio_final_mouse * ventas[1]['cantidad']
venta103 = precio_final_monitor * ventas[2]['cantidad']
venta104 = precio_final_mouse * ventas[3]['cantidad']
venta105 = precio_final_audifonos * ventas[4]['cantidad']

print(f'Venta 101: Ana compró 1 {productos[0]['nombre']} y pagó ${venta101}')
print(f'Venta 102: Luis compró 2 {productos[1]['nombre']} y pagó ${venta102}')
print(f'Venta 103: Sofía compró 1 {productos[3]['nombre']} y pagó ${venta103}')
print(f'Venta 104: Carlos compró 1 {productos[1]['nombre']} y pagó ${venta104}')
print(f'Venta 105: Ana compró 3 {productos[4]['nombre']} y pagó ${venta105}')

# Reto 5

ingreso_total  = venta101 + venta102 + venta103 + venta104 + venta105
print(f'Ingreso total: ${ingreso_total }')