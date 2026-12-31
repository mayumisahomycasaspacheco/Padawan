class Planeta:
    def __init__(self, nombre, descripcion, lugar1, texto1, lugar2, texto2, lugar3, texto3):
        self.nombre = nombre
        self.descripcion = descripcion
        self.lugar1 = lugar1
        self.texto1 = texto1
        self.lugar2 = lugar2
        self.texto2 = texto2
        self.lugar3 = lugar3
        self.texto3 = texto3
        
    def explorar(self):
        print("")
        print("---", self.nombre, "---")
        print(self.descripcion)
        
        opcion = ""
        while opcion != "4":
            print("")
            print("1.", self.lugar1)
            print("2.", self.lugar2)
            print("3.", self.lugar3)
            print("4. Volver a la nave")
            opcion = input(">>> ")
            opcion = opcion.strip()
            
            if opcion == "1":
                print(self.texto1)
            elif opcion == "2":
                print(self.texto2)
            elif opcion == "3":
                print(self.texto3)
            elif opcion != "4":
                print("Opcion no válida.")