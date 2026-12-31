from jugador import Jugador
from juego import Juego

def crear_personaje():
    nombre = ""
    while nombre == "":
        nombre = input("¿Cómo te llamas, padawan?: ")
        nombre = nombre.strip()
        
    colores = {"1": "azul", "2": "verde", "3": "morado"}
    opcion = ""
    while opcion not in colores:
        opcion = input("Elige tu sable (1: azul, 2: verde, 3: morado)")
        opcion = opcion.strip()
        
    color = colores[opcion]
    jugador = Jugador(nombre, color)
    return jugador

def mostrar_menu():
    while True:
        print("==========EL CAMINO DEL PADAWAN==========")
        print("1. Nueva Partida")
        print("2. Salir")
        opcion = input(">>> ")
        opcion = opcion.strip()
        
        if opcion == "1":
            jugador = crear_personaje()
            juego = Juego(jugador)
            juego.jugar()
        
        if opcion == "2":
            print("Que la Fuerza te acompañe.")
            break
        else:
            print("Opcion no válida.")

mostrar_menu()