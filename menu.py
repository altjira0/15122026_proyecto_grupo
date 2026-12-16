# elegimos un diccionario llamado valores_planetas para almacenar el nombre del
# planeta como una clave que es un numero ordenado del 1 al 8 segun su posicion en el sistema solar.
valores_planetas = {
    "Mercurio": 1,
    "Venus": 2,
    "Tierra": 3,
    "Marte": 4,
    "Júpiter": 5,
    "Saturno": 6,
    "Urano": 7,
    "Neptuno": 8
}

# Función para normalizar el texto ingresado por el usuario
# Evita errores tipo mayusculas, minusculas, acentos...
def normalizar(texto):
    texto = texto.strip().lower()
    vocales_con_tilde = "áéíóúü"
    vocales_sin_tilde = "aeiouu"

    # Las dos cadenas tienen las vocales en el mismo orden.
    for i in range(len(vocales_con_tilde)):
        texto = texto.replace(vocales_con_tilde[i], vocales_sin_tilde[i])

    return texto


#funcion menu llamado elegir_planeta que permite al usuario elegir un planeta y el tipo de órbita que desea mostrar.
# Muestra una lista de los planetas disponibles e invita a escribir el nombre de uno de ellos.
# Si el planeta no existe o no se encuentra, pedirá que al menosescriba las tres primeras letras del nombre del planeta.



def elegir_planeta():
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

        primeras_letras = nombre[:3]
        planeta_encontrado = None

        for planeta in valores_planetas:
            if normalizar(planeta)[:3] == primeras_letras:
                planeta_encontrado = planeta
                break

        if planeta_encontrado is None:
            print("Ningún planeta empieza por esas tres letras.")
            continue

        while True:
            respuesta = normalizar(
                input(f"¿Quieres ver la órbita de {planeta_encontrado}? (si/no): ")
            )

            if respuesta == "si" or respuesta == "s" or respuesta == "y":
                return planeta_encontrado
            elif respuesta == "no" or respuesta == "n":
                break
            else:
                print("Escribe «si» o «no».")

# funcion elegir_tipo_orbita que permite al usuario elegir el tipo de órbita que desea mostrar.
#para hacerlo mas sencillo, el usuario puede elegir entre dos opciones: órbita elíptica o circular.
#si el usuario elije algo distinto a 1 o 2 se le pedira que elija una de las dos opciones disponibles.
#en este punto ya no se permite salir del programa, ya que el usuario ya ha elegido un planeta y
#se espera que elija un tipo de órbita para mostrar.

def elegir_tipo_orbita():
    print("\n¿Qué tipo de órbita quieres mostrar?")
    print("1. Elíptica")
    print("2. Circular")

    while True:
        opcion = normalizar(input("Elige 1 o 2: "))

        if opcion == "1" or opcion == "eliptica":
            return 1
        elif opcion == "2" or opcion == "circular":
            return 2
        else:
            print("Escribe «1» para elíptica o «2» para circular.")


def menu():
    planeta_elegido = elegir_planeta()

    if planeta_elegido is None:
        return None

    valor_planeta = valores_planetas[planeta_elegido]
    print(f"Has elegido {planeta_elegido}. Su valor es {valor_planeta}.")

    valor_orbita = elegir_tipo_orbita()
    print(f"Valor del tipo de órbita: {valor_orbita}.")

    return {
        "planeta elegido": valor_planeta,
        "Orbita elegida": valor_orbita
    }
# para iniciar el programa, llamamos a la función menu()
#y almacenamos el resultado en una variable llamada resultado.

if __name__ == "__main__":
    resultado = menu()
    print(resultado)


# Los resultados que se obtienen de la funcion menu() son un diccionario que contiene el valor del planeta elegido y el valor del tipo de órbita elegido.  
# para acceder a estos valores hay que llamarlos de la siguiente manera:
# resultado["planeta elegido"] para obtener el valor del planeta elegido (numero del 1 al 8)
# resultado["Orbita elegida"] para obtener el valor del tipo de órbita elegido. (numero del 1 al 2)