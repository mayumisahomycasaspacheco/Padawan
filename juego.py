import random
from enemigo import Enemigo
from planeta import Planeta
from lore import mostrar_final

class Juego:
    def __init__(self, jugador):
        self.jugador = jugador
       
        self.tatooine = Planeta (
            "Tatooine", "Arena, dos soles y mucho calor.",
            "La cantina", "Suena música y un extraño te mira desde una esquina.",
            "El mercado", "Un comerciante intenta venderte un droide oxidado.",
            "El desierto", "Encuentras huellas enormes en la arena."
        )
        
        self.hoth = Planeta(
            "Hoth", "Nieve hasta donde alcanza la vista.",
            "La base", "Los soldados reparan una nave congelada.",
            "La cueva", "Escuchas un gruñido en la oscuridad.",
            "La llanura", "El viento casi no te deja caminar."
        )
        
        self.endor = Planeta(
            "Endor", "Un bosque de árboles gigantes.",
            "La aldea", "Unos ewoks te ofrecen comida",
            "El río", "El agua está tan clara que ves tu reflejo.",
            "El búnker", "Hallas una puerta metálica cubierta de hojas."
        )
        
    def viajar(self):
        print("")
        print("¿A que planeta quieres ir?")
        print("1. Tatooine")
        print("2. Hoth")
        print("3. Endor")
        opcion = input(">>> ")
        opcion = opcion.strip()
        
        if opcion == "1":
            self.tatooine.explorar()
        elif opcion == "2":
            self.hoth.explorar()
        elif opcion == "3":
            self.endor.explorar()
        else:
            print("Ese planeta no existe.")
        
    def combatir(self, enemigo):
        print("")
        print("¡Aparece", enemigo.nombre, "!")
        
        while self.jugador.vida > 0 and enemigo.esta_vivo():
            print("")
            print("Tu vida: ", self.jugador.vida)
            print("Vida del enemigo: ", enemigo.vida)
            input("Presiona Enter para atacar...")
            
            danio = random.randint(5, 20)
            enemigo.recibir_danio(danio)
            print("Haces", danio, "de daño.")
            
            if enemigo.esta_vivo():
                danio = enemigo.atacar()
                self.jugador.recibir_danio(danio)
                print("Te hacen", danio, "de daño.")
        
        if self.jugador.vida > 0:
            print("¡Ganaste!")
        else:
            print("Perdiste el combate.")
            
        self.jugador.vida = 100
        
    def guardar(self):
        print("Guardado pendiente")
        
    def jugar(self):
        while True:
            self.jugador.mostrar_estado()
            print("1. Viajar")
            print("2. Guardar")
            print("3. Ir al final")
            print("4. Volver al menu")
            print("5. Entrenar")
            opcion = input(">>> ")
            opcion = opcion.strip()
            
            if opcion == "1":
                self.viajar()
            elif opcion == "2":
                self.guardar()
                
            elif opcion == "3":
                mostrar_final(self.jugador)
                return
            
            elif opcion == "4":
                return
            
            elif opcion == "5":
                droide = Enemigo("Un droide de práctica", 50, 10)
                self.combatir(droide)
            
            else:
                print("Opción no válida")