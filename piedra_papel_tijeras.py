import random

opciones = ['piedra', 'papel', 'tijeras']

def ordenador_decide_jugada():
    '''
    Elegir aleatoriamente piedra papel o tijeras.
    '''
    i = random.randint(0, 2)

    return opciones[i]

def usuario_decide_jugada():
    ''' 
    Pide al usuario que elija entre piedra, papel o tijeras y devuelve la elección.     
    '''
    eleccion_usuario = input("Elige piedra, papel o tijeras: ")
    while eleccion_usuario not in opciones:
        print("Elección no válida. Inténtalo de nuevo.")
        eleccion_usuario = input("Elige piedra, papel o tijeras: ")
    return eleccion_usuario

def determina_ganador(jugada_usuario, jugada_ordenador):
    if not(jugada_usuario in opciones or jugada_ordenador in opciones):
        raise ValueError
    if jugada_usuario == jugada_ordenador:
        return "Empate"
    elif jugada_usuario == "piedra" and jugada_ordenador == "tijeras":
        return "Ganaste"
    elif jugada_usuario == "tijera" and jugada_ordenador == "papel":
        return "Ganaste"
    elif  jugada_usuario == "papel" and jugada_ordenador == "piedra":
        return "Ganaste"
    else:
        return "Perdiste"
    
def jugar():
    print("¡Bienvenido a Piedra, Papel o Tijeras!")
    pc = ordenador_decide_jugada()
    jugador = usuario_decide_jugada()
    resultado = determina_ganador(jugada_usuario=jugador, jugada_ordenador=pc)
    print(f"El pc ha elegido {pc}")
    print(resultado)
    
def jugar_torneo(rondas:int):
    print(f"¡Bienvenido al torneo de {rondas} rondas")
    jugadas = 0
    puntos_pc = 0
    puntos_jugador = 0 

    while jugadas < rondas:
        pc = ordenador_decide_jugada()
        jugador = usuario_decide_jugada()
        resultado = determina_ganador(jugada_usuario=jugador, jugada_ordenador=pc)

        if resultado == "Ganaste":
            puntos_jugador+=1
            jugadas+=1

        elif resultado == "Perdiste":
            puntos_pc+=1
            jugadas+=1
        print("en esta ronda "+resultado)
    print(f"Ganaste {puntos_jugador} veces y perdiste {puntos_pc} veces")  
    if puntos_jugador > puntos_pc:
        print("¡Felicidades! ¡Has ganado el torneo!")
    elif puntos_jugador < puntos_pc:
        print("Lo siento, has perdido el torneo.")
    

if __name__ == "__main__":
    jugar_torneo(3)