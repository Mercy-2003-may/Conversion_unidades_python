"""
Programa para convertir kilómetros a metros.
Solicita una distancia en kilómetros y la convierte a metros.
"""

# Límite para evaluar la distancia (en metros)
LIMITE_METROS = 500

# Solicitar la distancia en kilómetros
kilometros = float(input("Ingresa la distancia en kilómetros: "))

# Conversión de kilómetros a metros
metros = kilometros * 1000

# Evaluar si la distancia supera el límite
distancia_larga = metros > LIMITE_METROS

# Mostrar resultados
print("La distancia en metros es:", metros)

if distancia_larga:
    print("La distancia es mayor a", LIMITE_METROS, "metros.")
else:
    print("La distancia es menor o igual a", LIMITE_METROS, "metros.")
