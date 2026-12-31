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
        print("Combate pendiente")
        
    def guardar(self):
        print("Guardado pendiente")
        
    def jugar(self):
        while True:
            self.jugador.mostrar_estado()
            print("1. Viajar")
            print("2. Guardar")
            print("3. Ir al final")
            print("4. Volver al menu")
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
            else:
                print("Opción no válida")