import math
import matplotlib.pyplot as plt

pi = math.pi
M = 1.98e30      # masa del Sol (kg)
G = 6.67e-11     # constante gravitacional


def calc_Elipse(A, e):
    c = A * e                              # distancia centro-foco
    b = (A**2 - c**2) ** 0.5               # semieje menor
    tp = 2 * pi * ((A**3) / (G * M)) ** 0.5   # periodo (Kepler)
    w = 2 * pi / tp                        # velocidad angular
    return w, tp, b, c


def calc_Circular(A):
    w = ((G * M) / (A**3)) ** 0.5
    tp = 2 * pi / w
    return w, tp


def calc_rad_relativo(R_planeta):
    # tamaño del punto: crece con el radio, pero suavizado
    return 20 * (R_planeta / 6.371e6) ** 0.5


def animacion(A, e, R_planeta, n, nombre):
    s = calc_rad_relativo(R_planeta)

    if n == 1:                       # 1 = elíptica
        w, tp, b, c = calc_Elipse(A, e)
        semi_x, semi_y, desplaza = A, b, -c
    else:                            # 2 = circular
        w, tp = calc_Circular(A)
        semi_x, semi_y, desplaza = A, A, 0

    dt = tp / 300
    max_r = A * (1 + e)

    fig = plt.figure(figsize=(8, 6))
    ax = fig.add_subplot(111, projection="3d")
    ax.set_xlim(-max_r, max_r)
    ax.set_ylim(-max_r, max_r)
    ax.set_zlim(-max_r * 0.2, max_r * 0.2)
    ax.set_xlabel("X (m)")
    ax.set_ylabel("Y (m)")
    ax.set_zlabel("Z (m)")
    ax.scatter([0], [0], [0], color="gold", s=400, label="Sol")
    planeta = ax.scatter([desplaza + semi_x], [0], [0], color="blue", s=s, label=nombre)
    ax.legend()

    t_sim = 0.0
    plt.ion()
    plt.show()
    while plt.fignum_exists(fig.number):
        t_sim += dt
        x = desplaza + semi_x * math.cos(w * t_sim)
        y = semi_y * math.sin(w * t_sim)
        planeta._offsets3d = ([x], [y], [0])
        ax.set_title(f"{nombre} - Tiempo simulado: {t_sim / 86400:.1f} días")
        plt.pause(0.08)
