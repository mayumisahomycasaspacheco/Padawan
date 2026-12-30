def mostrar_menu():
    while True:
        print("==========EL CAMINO DEL PADAWAN==========")
        print("1. Nueva Partida")
        print("2. Salir")
        opcion = input(">>> ")
        opcion = opcion.strip()
        
        if opcion == "2":
            print("Que la Fuerza te acompañe.")
            break
        else:
            print("Opcion no válida.")

mostrar_menu()