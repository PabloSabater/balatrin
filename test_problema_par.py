#!/usr/bin/env python3
"""
Test específico para el problema del par con 3 cartas
"""

from carta import Carta
from old.poker_engine_old import ManoPoker

def test_problema_par():
    print("🔍 Reproduciendo el problema específico del par con 3 cartas\n")

    # Tu caso específico: par de 6s + un 3
    cartas = [
        Carta('6', 6, 'spades'),   # Debería puntuar
        Carta('6', 6, 'hearts'),   # Debería puntuar
        Carta('3', 3, 'diamonds') # NO debería puntuar
    ]

    print("Cartas antes de evaluar:")
    for i, carta in enumerate(cartas):
        print(f"  {i+1}. {carta} - esPuntuable: {carta.esPuntuable}")

    # Crear la mano y evaluar
    mano = ManoPoker(cartas)

    print(f"\nTipo de mano detectado: {mano.tipo_mano}")
    print(f"Cartas importantes identificadas: {len(mano.cartas_importantes)}")
    for i, carta in enumerate(mano.cartas_importantes):
        print(f"  Importante {i+1}: {carta}")

    print("\nCartas después de evaluar:")
    for i, carta in enumerate(cartas):
        estado = "PUNTÚA ✅" if carta.esPuntuable else "NO PUNTÚA ❌"
        print(f"  {i+1}. {carta} - {estado}")

    # Calcular puntuación
    puntuacion = mano.calcular_puntuacion()
    chips_cartas = sum(c.puntaje for c in cartas if c.esPuntuable)

    print(f"\nRESULTADOS:")
    print(f"Chips base del par: 10")
    print(f"Chips de cartas puntuables: {chips_cartas}")
    print(f"Total chips: {puntuacion['chips']}")
    print(f"Multiplicador: {puntuacion['mult']}")
    print(f"Puntuación final: {puntuacion['total']}")

    print(f"\n🎯 El 3 {'SÍ está puntuando' if cartas[2].esPuntuable else 'NO está puntuando'}")

    if cartas[2].esPuntuable:
        print("❌ PROBLEMA CONFIRMADO: El 3 no debería puntuar")
    else:
        print("✅ TODO CORRECTO: Solo el par está puntuando")

if __name__ == "__main__":
    test_problema_par()
