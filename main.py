import random
import time
import turtle

import funciones as f

# ---------- Configuración de la carrera ----------
SALIDA = -260                     # x de la línea de salida
META = 260                        # x de la línea de meta
CARRILES = [150, 50, -50, -150]   # y de cada carril (de arriba a abajo)
PASO_RIVAL = 3                    # el paso más grande de una rival
CUANTAS_ROCAS = 4                 # NUEVO
CUANTAS_COMIDAS = 6               # NUEVO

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

    # NUEVO 3b. Rocas: CUANTAS_ROCAS en lugares al azar de la pista
    rocas = []
    for i in range(CUANTAS_ROCAS):
        x = random.randint(SALIDA + 80, META - 60)
        y = random.choice(CARRILES)
        rocas.append(f.nueva_roca(x, y))

    # NUEVO 3c. Comida: CUANTAS_COMIDAS en lugares al azar
    comidas = []
    for i in range(CUANTAS_COMIDAS):
        x = random.randint(SALIDA + 80, META - 60)
        y = random.choice(CARRILES)
        comidas.append(f.nueva_comida(x, y))

    # NUEVO 3d. Energía, mochila y marcador
    energia = 10
    mochila = []
    marcador = f.nuevo_lapiz()
    f.actualizar_marcador(marcador, energia, mochila)

    # 4. Cuenta regresiva y DESPUÉS conectar las teclas (¡sin trampa!)
    f.cuenta_regresiva(pantalla)
    f.activar_teclas(pantalla, jugadora, CARRILES)

    # 5. La carrera
    ganadora = ""
    jugando = True
    while jugando:
        # 5a. Cada rival avanza un paso al azar entre 0 y PASO_RIVAL
        for rival in rivales:
            rival.forward(random.randint(0, PASO_RIVAL))
            # Si una rival cruzó la meta, ganó ella
            if rival.xcor() >= META:
                ganadora = "rival"
                jugando = False

        # 5b. Si Chispa cruzó la meta, ¡ganamos!
        if jugadora.xcor() >= META:
            ganadora = "jugadora"
            jugando = False

        # NUEVO 5c. ¿Chispa chocó con una roca?
        for roca in rocas:
            if f.toca(jugadora, roca, 25):
                jugadora.backward(30)
                energia = energia - 2
                roca.goto(random.randint(SALIDA + 80, META - 60), random.choice(CARRILES))
                f.actualizar_marcador(marcador, energia, mochila)

        # NUEVO 5d. ¿Chispa alcanzó comida?
        for comida in comidas:
            if f.toca(jugadora, comida, 25):
                energia = energia + 2
                mochila.append(comida.emoji)
                f.poner_comida(comida, random.randint(SALIDA + 80, META - 60), random.choice(CARRILES))
                f.actualizar_marcador(marcador, energia, mochila)

        # NUEVO 5e. Sin energía, perdemos
        if energia <= 0:
            ganadora = "sin energia"
            jugando = False

        pantalla.update()
        time.sleep(0.03)

    # 6. El final
    f.desactivar_teclas(pantalla)
    if ganadora == "jugadora":
        f.escribir("¡GANASTE! 🏆", 0, 40, "#E91E8C", 40)
        f.escribir("🎒 Comidas en la mochila: " + str(len(mochila)), 0, 0, "#8E44AD", 18)   # NUEVO
        f.lanzar_confeti(pantalla)                                                    # NUEVO
    elif ganadora == "rival":
        f.escribir("¡Una rival llegó primero! 🐢💨", 0, 40, "#C0392B", 30)
    else:
        f.escribir("¡Sin energía! 😿", 0, 40, "#C0392B", 30)               # NUEVO


# ---------- Jugar una y otra vez ----------
while True:
    jugar()
    f.esperar_enter(pantalla)
    pantalla.clear()
    pantalla = f.nueva_pantalla(700, 560, "#FFF0F7", "Carrera de Tortugas")
