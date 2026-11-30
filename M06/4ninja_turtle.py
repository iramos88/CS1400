"""
====================================================================
Proyecto: Dibujar una pizza con Python Turtle
====================================================================
En este ejercicio aprenderás el PODER DE LAS FUNCIONES:
1. Reutilización: Escribe el código una vez y úsalo muchas veces.
2. Modularidad: Rompe un problema grande (una tarta) en problemas 
   pequeños (porciones/triángulos).
3. Parámetros: Cambia el comportamiento de tu dibujo pasando 
   diferentes argumentos (tamaño, número de rebanadas, color).
====================================================================
"""

import math
import turtle

# ==================================================================
# 1. Configuración Inicial del Entorno
# ==================================================================
pantalla = turtle.Screen()
pantalla.setup(width=900, height=500)
pantalla.bgcolor("lightcyan")
pantalla.title("El Poder de las Funciones: Tarta de Triángulos")

t = turtle.Turtle()
t.shape("turtle")
t.speed(5)


# ==================================================================
# 2. Definición de Funciones
# ==================================================================

# TODO 1: Dibuja una porción triangular de la tarta.
def dibujar_triangulo(t, longitud, angulo, color_relleno="orange"):
    """Dibuja una porción triangular y deja la tortuga lista para la siguiente."""
    mitad_angulo_radianes = math.radians(angulo / 2)
    base = 2 * longitud * math.sin(mitad_angulo_radianes)
    angulo_giro_base = 90 + angulo / 2

    t.color("darkred", color_relleno)
    t.begin_fill()
    t.forward(longitud)
    t.left(angulo_giro_base)
    t.forward(base)
    t.left(angulo_giro_base)
    t.forward(longitud)
    t.left(180)
    t.end_fill()

def dibujar_tarta(t, n_porciones, longitud, color_relleno):
    """Dibuja una tarta completa dividida en porciones triangulares."""
    angulo = 360 / n_porciones
    for _ in range(n_porciones):
        dibujar_triangulo(t, longitud, angulo, color_relleno)


def mover_tortuga(t, x, y):
    """Mueve la tortuga a las coordenadas indicadas sin dibujar."""
    t.penup()
    t.goto(x, y)
    t.setheading(0)
    t.pendown()


# ==================================================================
# 3. Demostración del Poder de las Funciones
# ==================================================================
# Dibuja tres tartas con diferentes tamaños y números de porciones.
mover_tortuga(t, -300, 0)
dibujar_tarta(t, n_porciones=6, longitud=90, color_relleno="orange")

mover_tortuga(t, -70, 0)
dibujar_tarta(t, n_porciones=12, longitud=110, color_relleno="gold")

mover_tortuga(t, 220, 0)
dibujar_tarta(t, n_porciones=4, longitud=75, color_relleno="tomato")

# Mantiene la ventana abierta hasta que hagas clic en ella.
pantalla.exitonclick()
