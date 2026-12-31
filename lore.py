FINALES = {
    "1": "Te nombran Caballero Jedi y ayuda a reconstruir la Orden.",
    "2": "Nadie puede vencerte, pero tus antiguos aliados se alejan.",
    "3": "Te retiras. Años después, un niño te pide que le enseñes.",
}

def mostrar_final(jugador):
    print("")
    print(f"{jugador.nombre}, encuentras un antiguo holocrón...")
    print("1. Entregarlo al Consejo")
    print("2. Abrirlo")
    print("3. Destruirlo")
    opcion = input("> ")
    
    if opcion in FINALES:
        print(FINALES[opcion])
    else:
        print("El holocrón se paga sin que hayas decidido.")
        
    input("Presiona Enter para volver al menú...")