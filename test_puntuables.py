#!/usr/bin/env python3
"""
Script de prueba para verificar la nueva funcionalidad de cartas puntuables
"""

from carta import Carta
from old.poker_engine_old import ManoPoker

def test_cartas_puntuables():
    """Prueba que solo las cartas importantes puntúen"""

    print("🃏 Probando el sistema de cartas puntuables\n")

    # Test 1: Trío con 5 cartas
    print("Test 1: Trío de 7s con cartas adicionales")
    cartas_trio = [
        Carta('7', 7, 'spades'),    # Parte del trío
        Carta('7', 7, 'hearts'),    # Parte del trío
        Carta('7', 7, 'diamonds'), # Parte del trío
        Carta('K', 10, 'clubs'),   # No debería puntuar
        Carta('A', 11, 'spades')   # No debería puntuar
    ]

    mano_trio = ManoPoker(cartas_trio)
    print(f"Tipo de mano: {mano_trio.tipo_mano}")
    print("Cartas jugadas:")
    for i, carta in enumerate(cartas_trio):
        estado = "PUNTÚA" if carta.esPuntuable else "NO PUNTÚA"
        print(f"  {i+1}. {carta} - {estado}")

    puntuacion = mano_trio.calcular_puntuacion()
    print(f"Puntuación: {puntuacion['total']} pts ({puntuacion['chips']} chips × {puntuacion['mult']})")
    print(f"Chips de cartas: {sum(c.puntaje for c in cartas_trio if c.esPuntuable)} (solo las 3 del trío)")
    print()

    # Test 2: Par con 5 cartas
    print("Test 2: Par de Reinas con cartas adicionales")
    cartas_par = [
        Carta('Q', 10, 'spades'),   # Parte del par
        Carta('Q', 10, 'hearts'),   # Parte del par
        Carta('5', 5, 'diamonds'), # No debería puntuar
        Carta('8', 8, 'clubs'),    # No debería puntuar
        Carta('A', 11, 'spades')   # No debería puntuar
    ]

    mano_par = ManoPoker(cartas_par)
    print(f"Tipo de mano: {mano_par.tipo_mano}")
    print("Cartas jugadas:")
    for i, carta in enumerate(cartas_par):
        estado = "PUNTÚA" if carta.esPuntuable else "NO PUNTÚA"
        print(f"  {i+1}. {carta} - {estado}")

    puntuacion = mano_par.calcular_puntuacion()
    print(f"Puntuación: {puntuacion['total']} pts ({puntuacion['chips']} chips × {puntuacion['mult']})")
    print(f"Chips de cartas: {sum(c.puntaje for c in cartas_par if c.esPuntuable)} (solo las 2 del par)")
    print()

    # Test 3: Escalera (todas las cartas deben puntuar)
    print("Test 3: Escalera (todas las cartas deben puntuar)")
    cartas_escalera = [
        Carta('5', 5, 'spades'),
        Carta('6', 6, 'hearts'),
        Carta('7', 7, 'diamonds'),
        Carta('8', 8, 'clubs'),
        Carta('9', 9, 'spades')
    ]

    mano_escalera = ManoPoker(cartas_escalera)
    print(f"Tipo de mano: {mano_escalera.tipo_mano}")
    print("Cartas jugadas:")
    for i, carta in enumerate(cartas_escalera):
        estado = "PUNTÚA" if carta.esPuntuable else "NO PUNTÚA"
        print(f"  {i+1}. {carta} - {estado}")

    puntuacion = mano_escalera.calcular_puntuacion()
    print(f"Puntuación: {puntuacion['total']} pts ({puntuacion['chips']} chips × {puntuacion['mult']})")
    print(f"Chips de cartas: {sum(c.puntaje for c in cartas_escalera if c.esPuntuable)} (todas las 5)")
    print()

    # Test 4: Par con 3 cartas (caso problemático)
    print("Test 4: Par con 3 cartas (caso problemático)")
    cartas_par_3 = [
        Carta('6', 6, 'spades'),   # Parte del par
        Carta('6', 6, 'hearts'),   # Parte del par
        Carta('3', 3, 'diamonds') # NO debería puntuar
    ]

    mano_par_3 = ManoPoker(cartas_par_3)
    print(f"Tipo de mano: {mano_par_3.tipo_mano}")
    print("Cartas jugadas:")
    for i, carta in enumerate(cartas_par_3):
        estado = "PUNTÚA" if carta.esPuntuable else "NO PUNTÚA"
        print(f"  {i+1}. {carta} - {estado}")

    puntuacion = mano_par_3.calcular_puntuacion()
    print(f"Puntuación: {puntuacion['total']} pts ({puntuacion['chips']} chips × {puntuacion['mult']})")
    print(f"Chips de cartas: {sum(c.puntaje for c in cartas_par_3 if c.esPuntuable)} (solo las 2 del par)")
    print(f"PROBLEMA: ¿El 3 está puntuando? {'SÍ' if cartas_par_3[2].esPuntuable else 'NO'}")
    print()

    # Test 5: Demostración de control manual
    print("Test 5: Control manual de cartas puntuables")
    cartas_manual = [
        Carta('A', 11, 'spades'),
        Carta('A', 11, 'hearts'),
        Carta('K', 10, 'diamonds')
    ]

    # Deshabilitar manualmente una carta del par
    cartas_manual[1].esPuntuable = False

    mano_manual = ManoPoker(cartas_manual)
    # Restaurar el control manual después de la evaluación
    cartas_manual[1].esPuntuable = False

    print(f"Tipo de mano: {mano_manual.tipo_mano}")
    print("Cartas jugadas (con control manual):")
    for i, carta in enumerate(cartas_manual):
        estado = "PUNTÚA" if carta.esPuntuable else "NO PUNTÚA (MANUAL)"
        print(f"  {i+1}. {carta} - {estado}")

    puntuacion = mano_manual.calcular_puntuacion()
    print(f"Puntuación: {puntuacion['total']} pts ({puntuacion['chips']} chips × {puntuacion['mult']})")
    print("✨ Se puede controlar dinámicamente qué cartas puntúan!")

if __name__ == "__main__":
    test_cartas_puntuables()
