import random
import time
import turtle

import funciones as f

# ---------- Configuración de la carrera ----------
SALIDA = -260                     # x de la línea de salida
META = 260                        # x de la línea de meta
CARRILES = [150, 50, -50, -150]   # y de cada carril (de arriba a abajo)

pantalla = f.nueva_pantalla(700, 560, "#FFF0F7", "Carrera de Tortugas")


def jugar():
    # 1. Dibujar la pista
    f.dibujar_pista(SALIDA, META)

    # 2. Crear a Chispa, la jugadora: morada, en la salida, en el carril de abajo
    jugadora = f.nueva_tortuga("#8E44AD", SALIDA, CARRILES[3])

    # 3. Crear la lista de rivales: una tortuga por carril, de los carriles 0, 1 y 2
    rivales = []
    colores_rivales = ["#E91E8C", "#5DADE2", "#58D68D"]
    for i in range(3):
        rival = f.nueva_tortuga(colores_rivales[i], SALIDA, CARRILES[i])
        rivales.append(rival)

    # 4. Conectar las teclas a Chispa
    f.activar_teclas(pantalla, jugadora, CARRILES)

    # 5. Bucle de prueba: solo dibuja la pantalla (en la clase 2 será la carrera)
    while True:
        pantalla.update()
        time.sleep(0.03)


jugar()
