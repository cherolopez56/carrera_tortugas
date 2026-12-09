import random
import time
import turtle

import funciones as f

# ---------- Configuración de la carrera ----------
SALIDA = -260                     # x de la línea de salida
META = 260                        # x de la línea de meta
CARRILES = [150, 50, -50, -150]   # y de cada carril (de arriba a abajo)
PASO_RIVAL = 3                    # NUEVO: el paso más grande de una rival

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

    # 4. NUEVO: cuenta regresiva y DESPUÉS conectar las teclas (¡sin trampa!)
    f.cuenta_regresiva(____)
    f.activar_teclas(pantalla, jugadora, CARRILES)

    # 5. NUEVO: la carrera
    ganadora = ""
    jugando = ____
    while ____:
        # 5a. Cada rival avanza un paso al azar entre 0 y PASO_RIVAL
        for rival in ____:
            rival.forward(____)
            # Si una rival cruzó la meta, ganó ella
            if rival.xcor() >= ____:
                ganadora = "rival"
                ____

        # 5b. Si Chispa cruzó la meta, ¡ganamos!
        if ____:
            ganadora = ____
            jugando = False

        pantalla.update()
        time.sleep(0.03)

    # 6. NUEVO: el final
    f.desactivar_teclas(pantalla)
    if ganadora == ____:
        f.escribir("¡GANASTE! 🏆", 0, 40, "#E91E8C", 40)
    ____:
        f.escribir("¡Una rival llegó primero! 🐢💨", 0, 40, "#C0392B", 30)


# ---------- NUEVO: jugar una y otra vez ----------
while True:
    ____
    f.esperar_enter(pantalla)
    pantalla.clear()
    pantalla = f.nueva_pantalla(700, 560, "#FFF0F7", "Carrera de Tortugas")
