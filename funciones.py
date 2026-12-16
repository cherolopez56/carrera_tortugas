import turtle
import random
import time

# =====================================================
#  CAJA DE HERRAMIENTAS (funciones de regalo)
#  Estas ya vienen hechas: solo las usamos.
# =====================================================

def nueva_pantalla(ancho, alto, color_fondo, titulo):
    pantalla = turtle.Screen()
    pantalla.setup(ancho, alto)
    pantalla.bgcolor(color_fondo)
    pantalla.title(titulo)
    pantalla.screensize(ancho - 10, alto - 10)   # para que en Mac quede centrada
    pantalla.tracer(0)
    return pantalla


def nuevo_lapiz():
    lapiz = turtle.Turtle()
    lapiz.hideturtle()
    lapiz.penup()
    return lapiz


def dibujar_pista(salida, meta):
    lapiz = nuevo_lapiz()
    # El pasto de la pista
    lapiz.goto(salida - 30, -210)
    lapiz.color("#EAF7EF")
    lapiz.begin_fill()
    for i in range(2):
        lapiz.forward(meta - salida + 60)
        lapiz.left(90)
        lapiz.forward(420)
        lapiz.left(90)
    lapiz.end_fill()
    # Las líneas de salida y meta: lunares de colores
    for x in [salida, meta]:
        for i in range(21):
            if i % 2 == 0:
                color = "#C39BD3"
            else:
                color = "#F5B7D0"
            lapiz.goto(x, -200 + i * 20)
            lapiz.dot(14, color)
    # Los letreros
    lapiz.color("#8E44AD")
    lapiz.goto(salida, -240)
    lapiz.write("SALIDA", align="center", font=("Arial", 14, "bold"))
    lapiz.goto(meta, -240)
    lapiz.write("META 🏁", align="center", font=("Arial", 14, "bold"))


def escribir(texto, x, y, color, tamano):
    lapiz = nuevo_lapiz()
    lapiz.goto(x, y)
    lapiz.color(color)
    lapiz.write(texto, align="center", font=("Arial", tamano, "bold"))
    return lapiz


def cuenta_regresiva(pantalla):
    for numero in ["3", "2", "1", "¡YA! 🚀"]:
        lapiz = escribir(numero, 0, -20, "#E91E8C", 60)
        pantalla.update()
        time.sleep(0.8)
        lapiz.clear()
    pantalla.update()


def desactivar_teclas(pantalla):
    for tecla in ["Right", "space", "Up", "Down"]:
        pantalla.onkey(None, tecla)

def nueva_roca(x, y):
    roca = turtle.Turtle()
    roca.shape("circle")
    roca.color("#7F8C8D")
    roca.shapesize(1.3)
    roca.penup()
    roca.goto(x, y)
    return roca


def nueva_comida(x, y):
    comida = nuevo_lapiz()
    comida.emoji = random.choice(["🥬", "🍓", "🥕"])
    poner_comida(comida, x, y)
    return comida


def poner_comida(comida, x, y):
    # Borra la comida y la dibuja en su nuevo lugar
    comida.clear()
    comida.goto(x, y - 14)
    comida.write(comida.emoji, align="center", font=("Arial", 20, "normal"))
    comida.goto(x, y)


def lanzar_confeti(pantalla):
    lapiz = nuevo_lapiz()
    colores = ["#E91E8C", "#8E44AD", "#F4D03F", "#58D68D", "#5DADE2"]
    for i in range(60):
        lapiz.goto(random.randint(-320, 320), random.randint(-200, 240))
        lapiz.dot(random.randint(6, 14), random.choice(colores))
    pantalla.update()

enter_presionado = False


def presionar_enter():
    global enter_presionado
    enter_presionado = True


def esperar_enter(pantalla):
    global enter_presionado
    escribir("Presiona ENTER para jugar otra vez", 0, -90, "#5D6D7E", 16)
    enter_presionado = False
    pantalla.onkey(presionar_enter, "Return")
    pantalla.listen()
    while not enter_presionado:
        pantalla.update()
        time.sleep(0.05)


# =====================================================
#  FUNCIONES QUE ESCRIBIMOS NOSOTRAS
# =====================================================

# ---------- Clase 1 ----------
def nueva_tortuga(color, x, y):
    # Crea una tortuga de un color, sin rastro, en el punto (x, y)
    tortuga = turtle.Turtle()
    tortuga.shape("turtle")
    tortuga.color(color)
    tortuga.penup()
    tortuga.goto(x, y)
    return tortuga


def activar_teclas(pantalla, jugadora, carriles):
    # Avanzar: un paso al azar entre 10 y 30
    def avanzar():
        jugadora.forward(random.randint(10, 30))

    # Subir de carril, solo si no estamos en el de hasta arriba
    def subir():
        if jugadora.ycor() < carriles[0]:
            jugadora.sety(jugadora.ycor() + 100)

    # Bajar de carril, solo si no estamos en el de hasta abajo
    def bajar():
        if jugadora.ycor() > carriles[-1]:
            jugadora.sety(jugadora.ycor() - 100)

    pantalla.listen()
    pantalla.onkey(avanzar, "Right")
    pantalla.onkey(avanzar, "space")
    pantalla.onkey(subir, "Up")
    pantalla.onkey(bajar, "Down")

# ---------- Clase 3 ----------
def toca(a, b, distancia):
    # Regresa True si las dos tortugas están más cerca que la distancia
    return a.distance(b) < distancia


def actualizar_marcador(marcador, energia, mochila):
    marcador.clear()
    marcador.goto(0, 235)
    marcador.color("#8E44AD")
    texto = "⚡ Energía: " + str(energia) + "     🎒 Mochila: " + str(len(mochila))
    marcador.write(texto, align="center", font=("Arial", 16, "bold"))
