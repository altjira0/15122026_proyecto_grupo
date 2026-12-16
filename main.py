import csv
from menu import menu
from funciones import animacion

def cargar_planetas(ruta="planetas.csv"):
    with open(ruta, encoding="utf-8") as f:
        return {int(fila["numero"]): fila for fila in csv.DictReader(f)}


planetas = cargar_planetas()
resultado = menu()

if resultado is not None:
    datos = planetas[resultado["planeta elegido"]]
    animacion(
        float(datos["semieje_mayor_m"]),
        float(datos["excentricidad"]),
        float(datos["radio_m"]),
        resultado["Orbita elegida"],
        datos["nombre"],
    )