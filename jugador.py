from alineacion import Alineacion

class Jugador:
    def __init__(self, nombre, sable):
        self.nombre = nombre
        self.sable = sable
        self.vida = 100
        self.puntos = 0
        
    def recibir_danio(self, cantidad):
        self.vida = max(0, self.vida - cantidad)
        
    def cambiar_puntos(self, cantidad):
        self.puntos += cantidad
        
    def alineacion(self):
        if self.puntos > 0:
            return Alineacion.Luz
        if self.puntos < 0:
            return Alineacion.Oscuridad
        return Alineacion.Neutral
    
    def mostrar_estado(self):
        print("")
        alineacion = self.alineacion()
        print("Nombre: ", self.nombre)
        print("Sable: ", self.sable)
        print("Vida: ", self.vida)
        print("Lado: ", alineacion.value)