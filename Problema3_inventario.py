#Nombre:_Heidy_Yurani_Mendez_Riaño
#Grupo:213022_1185
#Programa: Ingenieria_Multimedia
#Centro: Acacias

#[Código del artículo, Nombre del artículo, Stock actual, Stock mínimo requerido]
def verificar_inventario( actual, mínimo):
    if actual < mínimo:
        return mínimo - actual
    else:
        return 0
inventario_de_productos = [
 ["001", "Café", 2, 5],
 ["002", "Azúcar", 6, 3],
 ["003", "Leche", 1, 5],
 ["004", "Galletas_mini_chip", 3, 15],
 ["005", "Huevos", 2, 30], 
 ["006", "Pan", 20, 20],
 ["007", "Manzanas", 0, 5],
 ["008", "Bananos", 12, 10],
 ["009", "Tortillas", 1, 20],
 ["010", "Mangos", 2, 10]
]

for producto in inventario_de_productos:

    nombre = producto[1]
    Actual = producto[2]
    Minimo = producto[3]
    cantidad_a_pedir = verificar_inventario(Actual, Minimo)

    print(f"Producto: {nombre}, Stock actual: {Actual}, Stock mínimo requerido: {Minimo}, Cantidad a pedir: {cantidad_a_pedir}")
