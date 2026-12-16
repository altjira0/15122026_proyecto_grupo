
# Representación del sistema solar en 3D con Python

**Proyecto final de Introducción a la Informática**

**Autores:** Germán, Nerea, Ricardo y Diego A.

## ¿En qué consiste?

Este proyecto consiste en representar en 3D la órbita de cualquiera de los ocho planetas del sistema solar alrededor del Sol mediante una animación hecha con Python.

Al ejecutar el programa, aparece un menú desde el que se puede elegir el planeta que se quiere visualizar y el tipo de órbita: elíptica o circular. Después, se abre una ventana con la representación del movimiento del planeta y el tiempo que va transcurriendo.

## Características

- **Representación en 3D:** muestra el Sol y la órbita del planeta seleccionado.
- **Dos tipos de órbita:** permite elegir entre una órbita elíptica y una circular.
- **Distancias reales:** las distancias orbitales se representan utilizando valores reales en metros.
- **Tiempo acelerado:** la animación permite observar una vuelta completa en unos 24 segundos como mínimo, dependiendo del ordenador.
- **Ocho planetas disponibles:** se puede elegir cualquier planeta del sistema solar.
- **Menú interactivo:** permite seleccionar el planeta, elegir el tipo de órbita y salir del programa.

**Nota:** las distancias están representadas a escala real, pero los tamaños del Sol y de los planetas no están a escala para que puedan distinguirse correctamente.

## Archivos del proyecto

El proyecto está dividido en cuatro archivos principales:

| Archivo | Descripción |
|---|---|
| `main.py` | Es el archivo principal. Carga los datos, inicia el menú y ejecuta la animación. |
| `menu.py` | Se encarga del menú, la selección del planeta y la validación de las respuestas. |
| `funciones.py` | Contiene las constantes, los cálculos de las órbitas y la animación 3D. |
| `planetas.csv` | Contiene los datos necesarios de los ocho planetas para realizar los cálculos. |

## Instalación y ejecución

Para ejecutar el programa es necesario tener instalado **Python 3** y la librería **Matplotlib**.

1. Descargar el proyecto y abrir una terminal dentro de su carpeta.
2. Instalar Matplotlib con el siguiente comando:

   ```bash
   pip install matplotlib
   ```

3. Ejecutar el archivo principal:

   ```bash
   python main.py
   ```

4. Escribir el nombre del planeta que se quiere visualizar. Basta con introducir sus tres primeras letras.
5. Confirmar la selección y elegir el tipo de órbita:
   - `1` para una órbita elíptica.
   - `2` para una órbita circular.
6. Se abrirá la animación en 3D. Para terminar, solo hay que cerrar la ventana.

**Importante:** hay que ejecutar el programa desde la carpeta del proyecto para que pueda encontrar el archivo `planetas.csv`.

## Demo

[Ver demostración de la órbita de Mercurio](orbita.gif)

## Documentación

Para ver una explicación más detallada del funcionamiento del programa, los cálculos utilizados, el reparto de tareas y algunas posibles mejoras, se puede consultar el siguiente documento:

[Ver documento explicativo (PDF)](documento_orbitas.pdf)


