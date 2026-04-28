# Importamos las funciones desde el archivo funcion.py
from funcion import suma, resta, muliplicacion

# Llamamos a las funciones para realizar cálculos
print("--- Ejecutando funciones desde main.py ---")

print(f"Resultado de la suma: {suma(10, 5)}")
print(f"Resultado de la resta: {resta(20, 8)}")
print(f"Resultado de la multiplicación: {muliplicacion(5, 4)}")