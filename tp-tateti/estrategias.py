"""
Módulo de estrategias para el juego del Tateti

Este módulo contiene las estrategias para elegir la acción a realizar.
Los alumnos deben implementar la estrategia minimax.

Por defecto, se incluye una estrategia aleatoria como ejemplo base.
"""

import random
from typing import List, Tuple
from tateti import Tateti, JUGADOR_MAX, JUGADOR_MIN

def estrategia_aleatoria(tateti: Tateti, estado: List[List[str]]) -> Tuple[int, int]:
    """
    Estrategia aleatoria: elige una acción al azar entre las disponibles.
  
    Args:
        tateti: Instancia de la clase Tateti
        estado: Estado actual del tablero
        
    Returns:
        Tuple[int, int]: Acción elegida (fila, columna)

    Raises:
        ValueError: Si no hay acciones disponibles
    """
    acciones_disponibles = tateti.acciones(estado)
    if not acciones_disponibles:
        raise ValueError("No hay acciones disponibles")
    
    return random.choice(acciones_disponibles)

def estrategia_minimax(tateti: Tateti, estado: List[List[str]]) -> Tuple[int, int]:
    """
    Estrategia minimax: elige la mejor acción usando el algoritmo minimax.
    
    Args:
        tateti: Instancia de la clase Tateti
        estado: Estado actual del tablero
        
    Returns:
        Tuple[int, int]: Acción elegida (fila, columna)
        
    """

    # Jugador actual (S)
    jugador_actual = tateti.jugador(estado)

    #  Función para MAX (Jugador X o Primer Jugador)
    def max_valor(S):
        if tateti.test_terminal(S):        # Caso Base
            return tateti.utilidad(S, JUGADOR_MAX)
        
        valor = -float('inf')
        for A in tateti.acciones(S):
            valor = max(valor, min_valor(tateti.resultado(S, A)))
        return valor

    # Función para MIN (Jugador O o 2do. Jugador)
    def min_valor(S):
        if tateti.test_terminal(S):
            return tateti.utilidad(S, JUGADOR_MAX)
        
        valor = float('inf')
        for A in tateti.acciones(S):
            valor = min(valor, max_valor(tateti.resultado(S, A)))
        return valor

    # Arbol de Juego
    acciones_posibles = tateti.acciones(estado)
    mejor_accion = None

    if jugador_actual == JUGADOR_MAX:
        v_mejor = -float('inf')
        for A in acciones_posibles:
            valor_hijo = min_valor(tateti.resultado(estado, A))
            if valor_hijo > v_mejor:
                v_mejor = valor_hijo
                mejor_accion = A
    else:
        v_mejor = float('inf')
        for A in acciones_posibles:
            valor_hijo = max_valor(tateti.resultado(estado, A))
            if valor_hijo < v_mejor:
                v_mejor = valor_hijo
                mejor_accion = A

    return mejor_accion