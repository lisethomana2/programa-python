Soy Liseth Dayana Omaña Vásquez, de Cúcuta
Este es mi trabajo de la Fase 5, problema 2
Yo inventé este restaurante: Sabor de mi Tierra

Mi menú, cada fila es: nombre, categoría, precio
menu_cucuta = [
["Bandeja Paisa", "Plato fuerte", 28000],
["Mute Santandereano", "Plato fuerte", 24000],
["Arepa de Huevo", "Entrada", 8000],
["Limonada de Panela", "Bebida", 7000],
["Jalea Blanca con Queso", "Postre", 12000],
["Carne a la Llanera", "Plato fuerte", 32000],
["Jugo de Maracuyá", "Bebida", 9000]
]

Esto lo decidí yo para mi promoción
categoria_que_busco = "Plato fuerte"
precio_minimo = 20000
mi_descuento = 0.15

def calcular_precio_final(categoria_producto, precio_base):
# Aquí reviso las dos cosas al tiempo
if categoria_producto == categoria_que_busco and precio_base > precio_minimo:
# Si cumple, le quito el 15%
return precio_base - (precio_base * mi_descuento)
else:
# Si no cumple, lo dejo como estaba
return precio_base

print("--- MENÚ SABOR DE MI TIERRA - CÚCUTA ---")
for producto in menu_cucuta:
nombre = producto[0]
categoria = producto[1]
precio_base = producto[2]
precio_final = calcular_precio_final(categoria, precio_base)
print(f"Producto: {nombre} | Categoría: {categoria} | Precio base: {int(precio_final)}")