# ============================================
# PROGRAMA: Clasificación de compromiso
# Autor: Santiago Zuñiga Zambrano
# ============================================

# Lista vacía para guardar sesiones
sesiones = []

# Cantidad de clientes
cantidad = 5

# Ingreso de datos
for i in range(cantidad):

    print("\nCliente", i + 1)

    id_cliente = input("Ingrese el ID del cliente: ")
    duracion = int(input("Ingrese la duración en segundos: "))
    clics = int(input("Ingrese la cantidad de clics: "))

    # Guardar datos en la matriz
    sesiones.append([id_cliente, duracion, clics])


# Función para clasificar compromiso
def clasificar_compromiso(duracion, clics):

    if duracion > 180 and clics > 8:
        return "Alto"

    elif duracion < 60 or clics < 3:
        return "Bajo"

    else:
        return "Medio"


# Mostrar informe
print("\n===================================")
print(" INFORME DE COMPROMISO DE CLIENTES ")
print("===================================\n")

# Recorrer matriz
for sesion in sesiones:

    id_cliente = sesion[0]
    duracion = sesion[1]
    clics = sesion[2]

    clasificacion = clasificar_compromiso(duracion, clics)

    print("Cliente:", id_cliente)
    print("Clasificación:", clasificacion)
    print("-----------------------------")