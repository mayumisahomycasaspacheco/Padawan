import random

class Enemigo:
    def __init__(self, nombre, vida, danio_maximo):
        self.nombre = nombre
        self.vida = vida
        self.danio_maximo = danio_maximo
        
    def atacar(self):
        return random.randint(1, self.danio_maximo)