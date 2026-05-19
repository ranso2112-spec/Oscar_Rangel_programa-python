# Estudiante: Oscar Rangel
# Codigo: 1073692142
# Programa: Ingenieria electronica 
# Grupo: 213022_710

# Matriz menu
menu = [
    ["Empanada", "Comida_Rapida", 2500],
    ["Pizza", "Comida_Rapida", 8000],
    ["Pastel", "Comida_Rapida", 4000],
    ["Gaseosa", "Bebida", 3500],
    ["Cigarrillo", "Tabaco", 1500],
    ["Tinto", "Bebida", 1600]
]


def precio_final(categoria, precio):

    if categoria == "Comida_Rapida" and precio > 2400:
        return precio * 0.85   

    return precio

for Producto in menu:

    nombre = Producto[0]
    categoria = Producto[1]
    precio = Producto[2]

    Ultimo_valor = precio_final(categoria, precio)

    print("Producto:", nombre)
    print("Precio base:", precio)
    print("Precio final:", Ultimo_valor)
    print()