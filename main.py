"""
main.py
Programa principal: une el menú, el archivo de datos (planetas.csv)
y la animación.

Flujo:
  1. Se cargan los datos de los planetas desde planetas.csv.
  2. El menú devuelve el planeta y el tipo de órbita elegidos.
  3. Se toman los datos de ese planeta y se lanza la animación.
"""

import csv

from menu import menu
from funciones import animacion

def cargar_planetas(ruta="planetas.csv"):
    with open(ruta, encoding="utf-8") as f:
        return {int(fila["numero"]): fila for fila in csv.DictReader(f)}

def main():
    planetas = cargar_planetas()
    resultado = menu()

    if resultado is None:   # el usuario escribió «salir»
        return

    datos = planetas[resultado["planeta"]]
    animacion(
        float(datos["semieje_mayor_m"]),
        float(datos["excentricidad"]),
        float(datos["radio_m"]),
        resultado["orbita"],
        datos["nombre"],
    )


if __name__ == "__main__":
    main()
