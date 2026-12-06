# Problema 2 - Menu de restaurante con promocion


menu = [
    ["Bandeja Paisa", "Platos fuertes", 32000],
    ["Sopa de Mute", "Entradas", 14000],
    ["Churrasco", "Platos fuertes", 38000],
    ["Limonada de Coco", "Bebidas", 9500],
    ["Pasta Carbonara", "Platos fuertes", 24000],
    ["Tiramisu", "Postres", 15000]
]

categoria_objetivo = "Platos fuertes"
umbral = 25000

def calcular_precio_final(categoria, precio_base):
    if categoria == categoria_objetivo and precio_base > umbral:
        descuento = precio_base * 0.15
        return int(precio_base - descuento)
    return precio_base

def mostrar_menu(matriz):
    print("--- INFORME DE PROMOCIONES DEL MENU ---")
    for fila in matriz:
        nombre = fila[0]
        categoria = fila[1]
        precio_base = fila[2]
        precio_final = calcular_precio_final(categoria, precio_base)
        print("Producto:", nombre, "| Precio base:", precio_base, "| Precio final:", precio_final)

mostrar_menu(menu)
