"""
funciones.py
Física y animación de un modelo simplificado
de la órbita de un planeta alrededor del Sol.

Modelo simplificado:
  - Órbita plana, con el Sol en el origen (en un foco si es elíptica).
  - Velocidad angular constante 
  - El periodo se calcula con la 3.ª ley de Kepler.
Todas las unidades están en el SI.
"""
import math
import matplotlib.pyplot as plt

pi = math.pi
M = 1.98e30      # masa del Sol (kg)
G = 6.67e-11     # constante gravitacional

PASOS_POR_VUELTA = 300   # pasos de simulación en una órbita completa
PAUSA_FRAME = 0.08       # segundos reales entre fotogramas
SEGUNDOS_DIA = 86400


def calc_Elipse(A, e):
    """Calcula los parámetros de una órbita elíptica.

    A: semieje mayor (m).  e: excentricidad (0 = círculo).
    Devuelve (w, tp, b, c):
      w  velocidad angular (rad/s)
      tp periodo orbital (s)
      b  semieje menor (m)
      c  distancia del centro de la elipse al Sol, que está en un foco (m)
    """
    c = A * e                              # distancia centro-foco
    b = (A**2 - c**2) ** 0.5               # semieje menor
    tp = 2 * pi * ((A**3) / (G * M)) ** 0.5   # 3.ª ley de Kepler
    w = 2 * pi / tp                        # velocidad angular
    return w, tp, b, c


def calc_Circular(A):
    """Calcula los parámetros de una órbita circular de radio A (m).

    Igualando la gravedad a la fuerza centrípeta: w = sqrt(G·M / A³).
    Devuelve (w, tp): velocidad angular (rad/s) y periodo (s).
    """
    w = ((G * M) / (A**3)) ** 0.5
    tp = 2 * pi / w
    return w, tp


def calc_rad_relativo(R_planeta):
    """Tamaño del punto: crece con el radio para que
    Júpiter no tape el gráfico ni Mercurio desaparezca, pero suavizado."""
    return  R_planeta / (1.737 * (10**6))


def animacion(A, e, R_planeta, n, nombre):
    """Dibuja en 3D una vuelta completa del planeta alrededor del Sol.

    A: semieje mayor (m).  e: excentricidad.  R_planeta: radio (m).
    n: 1 = órbita elíptica, 2 = circular.  nombre: texto para leyenda y título.
    """
    tamano_punto = calc_rad_relativo(R_planeta)

    if n == 1:                       
        # 1 = elíptica.
        # En la elipse el centro se desplaza -c para dejar el Sol en un foco.
        w, tp, b, c = calc_Elipse(A, e)
        semi_x, semi_y, desplaza = A, b, -c
    else:                            
        # 2 = circular
        w, tp = calc_Circular(A)
        semi_x, semi_y, desplaza = A, A, 0

    dt = tp / PASOS_POR_VUELTA  # tiempo simulado que avanza cada fotograma
    max_r = A * (1 + e)         # distancia máxima, para fijar los ejes

    fig = plt.figure(figsize=(8, 6))
    ax = fig.add_subplot(111, projection="3d")
    ax.set_xlim(-max_r, max_r)
    ax.set_ylim(-max_r, max_r)
    ax.set_zlim(-max_r * 0.2, max_r * 0.2)
    ax.set_xlabel("X (m)")
    ax.set_ylabel("Y (m)")
    ax.set_zlabel("Z (m)")
    # Sol fijo en el origen y planeta en su posición inicial.
    ax.scatter([0], [0], [0], color="gold", s=400, label="Sol")
    planeta = ax.scatter([desplaza + semi_x], [0], [0],
                         color="blue", s=tamano_punto, label=nombre)
    ax.legend()
    # Bucle de animación: termina al cerrar la ventana.
    t_sim = 0.0
    plt.ion()
    plt.show()
    while plt.fignum_exists(fig.number):
        t_sim += dt
        x = desplaza + semi_x * math.cos(w * t_sim)
        y = semi_y * math.sin(w * t_sim)
        planeta._offsets3d = ([x], [y], [0])
        ax.set_title(f"{nombre} - Tiempo simulado: {t_sim / SEGUNDOS_DIA:.1f} días")
        plt.pause(PAUSA_FRAME)
