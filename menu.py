"""Menu.py
Pregunta al usuario qué planeta quiere ver y
qué tipo de órbita (elíptica o circular"""

# Valores_planeta asocia cada planeta a un número (1-8) según su posición respecto al Sol.
# Ese número coincide con la columna "numero" de planetas.csv
valores_planetas = {
    "Mercurio" : 1,
    "Venus" : 2,
    "Tierra" : 3,
    "Marte" : 4,
    "Júpiter" : 5,
    "Saturno" : 6,
    "Urano" : 7,
    "Neptuno" : 8,
}
    
# Códigos de los tipos de órbita (los usa también funciones.animacion)
ORBITA_ELIPTICA = 1
ORBITA_CIRCULAR = 2


def normalizar(texto):
    """ Función para normalizar el texto ingresado por el usuario
    Evita errores tipo mayusculas, minusculas, acentos..."""
    
    texto = texto.strip().lower()
    vocales_con_tilde = "áéíóúü"
    vocales_sin_tilde = "aeiouu"

    # Las dos cadenas tienen las vocales en el mismo orden.
    for i in range(len(vocales_con_tilde)):
        texto = texto.replace(vocales_con_tilde[i], vocales_sin_tilde[i])

    return texto


def elegir_planeta():
    """Muestra los planetas disponibles y pide un planeta al usuario
    y devuelve su nombre, o None si escribe «salir».
    Basta con escribir las tres primeras letras (p. ej. «jup» -> Júpiter).
    Antes de devolver el planeta se pide confirmación (si/no)."""

    print("=== ÓRBITAS DEL SISTEMA SOLAR ===")
    print("Planetas disponibles:")

    for planeta in valores_planetas:
        print("-", planeta)

    print("Escribe «salir» para terminar.")

    while True:
        nombre = normalizar(input("\nEscribe el nombre de un planeta: "))

        if nombre == "salir":
            return None

        if len(nombre) < 3:
            print("Escribe al menos las tres primeras letras.")
            continue
    # Busca el planeta cuyas tres primeras letras coinciden.
        primeras_letras = nombre[:3]
        planeta_encontrado = None

        for planeta in valores_planetas:
            if normalizar(planeta)[:3] == primeras_letras:
                planeta_encontrado = planeta
                break

        if planeta_encontrado is None:
            print("Ningún planeta empieza por esas tres letras.")
            continue
        #Pide confirmación (si/no).Con ''no'' se vuelve a pedir otro planeta.
        #Puedes escribir y ó n. 
        while True:
            respuesta = normalizar(
                input(f"¿Quieres ver la órbita de {planeta_encontrado}? (si/no): ")
            )

            if respuesta in ("si", "s", "y") :
                return planeta_encontrado
            elif respuesta in ("no", "n"):
                break
            else:
                print("Escribe «si» o «no» tontoelculo ")


def elegir_tipo_orbita():
    """Pregunta el tipo de órbita y devuelve 1 (elíptica) o 2 (circular).
    Si el usuario elije algo distinto a 1 o 2 se le pedira que elija una de las dos opciones disponibles.
    Aquí ya no se puede salir: el usuario ha elegido planeta y debe elegir órbita."""
    
    print("\n¿Qué tipo de órbita quieres mostrar?")
    print("1. Elíptica")
    print("2. Circular")

    while True:
        opcion = normalizar(input("Elige 1 o 2: "))

        if opcion in ("1", "eliptica"):
            return ORBITA_ELIPTICA
        elif opcion in ("2", "circular"):
            return ORBITA_CIRCULAR
        else:
            print("Escribe «1» para elíptica o «2» para circular.")


def menu():
    """Ejecuta el menú completo.
    Devuelve un diccionario con:
      "planeta": número del planeta (1-8)
        "orbita":  1 (elíptica) o 2 (circular)
    o None si el usuario decide salir."""
    planeta_elegido = elegir_planeta()
    
    if planeta_elegido is None:
        return None

    orbita = elegir_tipo_orbita()

    return {
        "planeta": valores_planetas[planeta_elegido],
        "orbita": orbita,
    
    }

""" ¡ANTIGUA! 
def menu():
    planeta_elegido = elegir_planeta()

    if planeta_elegido is None:
        return None

    valor_planeta = valores_planetas[planeta_elegido]
    print(f"Has elegido {planeta_elegido}. Su valor es {valor_planeta}.")

    valor_orbita = elegir_tipo_orbita()
    print(f"Valor del tipo de órbita: {valor_orbita}.")

    return {
        "Planeta elegido": valor_planeta,
        "Orbita elegida": valor_orbita,"""

if __name__ == "__main__":
    print(menu())

"""if final ANTIGUO!
# para iniciar el programa, llamamos a la función menu()
#y almacenamos el resultado en una variable llamada resultado.

if __name__ == "__main__":
    resultado = menu()
    print(resultado)"""


# esto?? Los resultados que se obtienen de la funcion menu() son un diccionario que 
# contiene el valor del planeta elegido y el valor del tipo de órbita elegido.  
# para acceder a estos valores hay que llamarlos de la siguiente manera:
# resultado["planeta elegido"] para obtener el valor del planeta elegido (numero del 1 al 8)
# resultado["Orbita elegida"] para obtener el valor del tipo de órbita elegido. (numero del 1 al 2)


