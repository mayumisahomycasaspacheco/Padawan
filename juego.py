from planeta import Planeta
from lore import mostrar_final

class Juego:
    def __init__(self, jugador):
        self.jugador = jugador
        self.planetas = [
            Planeta("Tatooine", "Arena, dos soles y muy poca agua."),
            Planeta("Hoth", "Nieve hasta donde alcanza la vista."),
            Planeta("Endor", "Un bosque de árboles gigantes."),
        ]
        
    def viajar(self):
        print("Viaje pendiente.")
        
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