import random

class Enemigo:
    def __init__(self, nombre, vida, danio_maximo):
        self.nombre = nombre
        self.vida = vida
        self.danio_maximo = danio_maximo
        
    def atacar(self):
        danio = random.randint(1, self.danio_maximo)
        return danio
    
    def recibir_danio(self, cantidad):
        self.vida = self.vida - cantidad
        if self.vida < 0:
            self.vida = 0
    
    def esta_vivo(self):
        return self.vida > 0