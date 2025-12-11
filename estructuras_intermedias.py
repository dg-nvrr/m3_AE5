# actividad: estructuras intermedias
# archivo: estructuras_intermedias.py

print("--- 1. Actualizar valores en diccionarios y listas ---")

# datos q nos dieron al principio
matriz = [[10, 15, 20], [3, 7, 14]]

cantantes = [
    {"nombre": "Ricky Martin", "pais": "Puerto Rico"},
    {"nombre": "Chayanne", "pais": "Puerto Rico"}
]

ciudades = {
    "México": ["Ciudad de México", "Guadalajara", "Cancún"],
    "Chile": ["Santiago", "Concepción", "Viña del Mar"]
}

coordenadas = [
    {"latitud": 8.2588997, "longitud": -84.9399704}
]

# hacemos los cambios q piden:
# 1. cambia el 3 x un 6 (ta en la fila 1, col 0)
matriz[1][0] = 6

# 2. cambia nombre del 1er cantante
cantantes[0]["nombre"] = "Enrique Martín Morales"

# 3. en ciudades, saca cancun y pon monterrey (mexico, pos 2)
ciudades["México"][2] = "Monterrey"

# 4. en coordenadas, cambia la latitud x este valor
coordenadas[0]["latitud"] = 9.9355431

# imprimo pa checar q todo este bien
print(f"Matriz modificada: {matriz}")
print(f"Cantantes modificados: {cantantes}")
print(f"Ciudades modificadas: {ciudades}")
print(f"Coordenadas modificadas: {coordenadas}")


print("\n--- 2. Recorrer una lista de diccionarios ---")
# itero la lista pa imprimir cn el formato del bonus
for cantante in cantantes:
    print(f"nombre - {cantante['nombre']}, pais - {cantante['pais']}")


print("\n--- 3. Obtener valores específicos ---")
# imprimir solo los nombres x separado
print("Nombres:")
for cantante in cantantes:
    print(cantante["nombre"])

# imprimir solo los paises x separado
print("Países:")
for cantante in cantantes:
    print(cantante["pais"])


print("\n--- 4. Recorrer un diccionario con listas como valores ---")
costa_rica = {
    "ciudades": ["San José", "Limón", "Cartago", "Puntarenas"],
    "comidas": ["gallo pinto", "casado", "tamales", "chifrijo", "olla de carne"]
}

# recorro el dicc imprimiendo cant, clave mayus y elementos
for clave, lista_valores in costa_rica.items():
    # imprime cuantos hay y la clave en mayuscula
    print(f"{len(lista_valores)} {clave.upper()}")
    
    # imprime cada cosa de la lista en lineas separadas
    for elemento in lista_valores:
        print(elemento)