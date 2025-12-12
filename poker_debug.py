#!/usr/bin/env python3
"""
Sistema de Debug para el Motor de Poker de Balatro
Permite probar manos específicas y verificar su evaluación correcta
"""

import sys
from old.carta_old import Carta
from old.poker_engine_old import crear_mano_test

class PokerDebugger:
    def __init__(self):
        self.casos_test = self.definir_casos_test()

    def definir_casos_test(self):
        """Define casos de test específicos para verificar el motor"""
        return {
            # Casos básicos
            'carta_alta': [('K', 'spades'), ('9', 'hearts'), ('7', 'diamonds'), ('5', 'clubs'), ('3', 'spades')],
            'par': [('A', 'spades'), ('A', 'hearts'), ('K', 'diamonds'), ('Q', 'clubs'), ('J', 'spades')],
            'doble_par': [('K', 'spades'), ('K', 'hearts'), ('Q', 'diamonds'), ('Q', 'clubs'), ('J', 'spades')],
            'trio': [('A', 'spades'), ('A', 'hearts'), ('A', 'diamonds'), ('K', 'clubs'), ('Q', 'spades')],

            # Escaleras
            'escalera': [('A', 'spades'), ('K', 'hearts'), ('Q', 'diamonds'), ('J', 'clubs'), ('10', 'spades')],
            'escalera_baja': [('A', 'spades'), ('5', 'hearts'), ('4', 'diamonds'), ('3', 'clubs'), ('2', 'spades')],

            # Colores
            'color': [('K', 'spades'), ('J', 'spades'), ('9', 'spades'), ('7', 'spades'), ('2', 'spades')],

            # Manos complejas
            'full_house': [('A', 'spades'), ('A', 'hearts'), ('A', 'diamonds'), ('K', 'clubs'), ('K', 'spades')],
            'poker': [('Q', 'spades'), ('Q', 'hearts'), ('Q', 'diamonds'), ('Q', 'clubs'), ('J', 'spades')],

            # Manos especiales
            'escalera_color': [('9', 'hearts'), ('8', 'hearts'), ('7', 'hearts'), ('6', 'hearts'), ('5', 'hearts')],
            'escalera_real': [('A', 'spades'), ('K', 'spades'), ('Q', 'spades'), ('J', 'spades'), ('10', 'spades')],

            # Casos edge
            'escalera_con_as_bajo': [('5', 'hearts'), ('4', 'diamonds'), ('3', 'clubs'), ('2', 'spades'), ('A', 'hearts')],
            'casi_escalera': [('A', 'spades'), ('K', 'hearts'), ('Q', 'diamonds'), ('J', 'clubs'), ('9', 'spades')],
            'casi_color': [('K', 'spades'), ('J', 'spades'), ('9', 'spades'), ('7', 'spades'), ('2', 'hearts')],
        }

    def ejecutar_test_individual(self, nombre, cartas_def):
        """Ejecuta un test individual y muestra los resultados"""
        print(f"\n{'='*60}")
        print(f"🧪 TESTING: {nombre.upper().replace('_', ' ')}")
        print(f"{'='*60}")

        # Crear la mano
        mano = crear_mano_test(cartas_def)

        # Mostrar cartas
        print("📋 Cartas de la mano:")
        for i, carta in enumerate(mano.cartas):
            print(f"  {i+1}. {carta}")

        # Mostrar evaluación
        print(f"\n🎯 Evaluación:")
        print(f"  Tipo de mano: {mano.tipo_mano.replace('_', ' ').title()}")
        print(f"  Ranking: {mano.puntuacion_ranking}/10")

        # Mostrar puntuación
        puntuacion = mano.calcular_puntuacion()
        print(f"\n💰 Puntuación (estilo Balatro):")
        print(f"  Chips base: {puntuacion['chips']}")
        print(f"  Multiplicador: {puntuacion['mult']}")
        print(f"  Total: {puntuacion['total']} puntos")

        # Mostrar cartas importantes
        if mano.cartas_importantes:
            print(f"\n⭐ Cartas que forman la mano:")
            for carta in mano.cartas_importantes:
                print(f"  - {carta}")

        return mano

    def ejecutar_todos_los_tests(self):
        """Ejecuta todos los casos de test"""
        print("🎮 SISTEMA DE DEBUG - MOTOR DE POKER BALATRO")
        print("=" * 60)

        resultados = {}

        for nombre, cartas_def in self.casos_test.items():
            mano = self.ejecutar_test_individual(nombre, cartas_def)
            resultados[nombre] = mano

        # Resumen final
        self.mostrar_resumen(resultados)

        return resultados

    def mostrar_resumen(self, resultados):
        """Muestra un resumen de todos los tests"""
        print(f"\n{'='*60}")
        print("📊 RESUMEN DE TESTS")
        print(f"{'='*60}")

        # Ordenar por ranking
        sorted_results = sorted(resultados.items(), key=lambda x: x[1].puntuacion_ranking, reverse=True)

        print(f"{'Mano':<20} {'Tipo':<15} {'Ranking':<8} {'Puntos':<8}")
        print("-" * 60)

        for nombre, mano in sorted_results:
            puntuacion = mano.calcular_puntuacion()
            tipo_display = mano.tipo_mano.replace('_', ' ').title()
            print(f"{nombre:<20} {tipo_display:<15} {mano.puntuacion_ranking:<8} {puntuacion['total']:<8}")

    def test_interactivo(self):
        """Modo interactivo para crear manos personalizadas"""
        print("\n🎮 MODO INTERACTIVO")
        print("=" * 40)
        print("Crea tu propia mano para testear!")
        print("Formato: valor,palo (ejemplo: A,spades)")
        print("Palos disponibles: spades, hearts, diamonds, clubs")
        print("Valores: A, 2-10, J, Q, K")
        print("Escribe 'salir' para terminar\n")

        while True:
            try:
                cartas_input = input("Introduce 5 cartas separadas por espacios: ").strip()

                if cartas_input.lower() == 'salir':
                    break

                # Parsear input
                cartas_def = []
                for carta_str in cartas_input.split():
                    if ',' not in carta_str:
                        print("❌ Formato incorrecto. Usa: valor,palo")
                        continue

                    valor, palo = carta_str.split(',')
                    cartas_def.append((valor.strip(), palo.strip()))

                if len(cartas_def) != 5:
                    print("❌ Necesitas exactamente 5 cartas")
                    continue

                # Testear la mano
                self.ejecutar_test_individual("mano_personalizada", cartas_def)
                print("\n" + "─" * 40)

            except KeyboardInterrupt:
                print("\n👋 ¡Hasta luego!")
                break
            except Exception as e:
                print(f"❌ Error: {e}")

def main():
    debugger = PokerDebugger()

    if len(sys.argv) > 1:
        comando = sys.argv[1].lower()

        if comando == 'all':
            # Ejecutar todos los tests
            debugger.ejecutar_todos_los_tests()

        elif comando == 'interactive':
            # Modo interactivo
            debugger.test_interactivo()

        elif comando in debugger.casos_test:
            # Ejecutar test específico
            cartas_def = debugger.casos_test[comando]
            debugger.ejecutar_test_individual(comando, cartas_def)

        else:
            print(f"❌ Comando desconocido: {comando}")
            mostrar_ayuda()

    else:
        # Menú interactivo
        mostrar_menu(debugger)

def mostrar_ayuda():
    """Muestra la ayuda del sistema de debug"""
    print("🎮 SISTEMA DE DEBUG - MOTOR DE POKER")
    print("=" * 40)
    print("Uso: python poker_debug.py [comando]")
    print("\nComandos disponibles:")
    print("  all          - Ejecutar todos los tests")
    print("  interactive  - Modo interactivo para crear manos")
    print("  [nombre]     - Ejecutar test específico")
    print("\nTests disponibles:")

    debugger = PokerDebugger()
    for nombre in debugger.casos_test.keys():
        print(f"  - {nombre}")

def mostrar_menu(debugger):
    """Muestra el menú principal"""
    while True:
        print("\n🎮 SISTEMA DE DEBUG - MOTOR DE POKER")
        print("=" * 40)
        print("1. Ejecutar todos los tests")
        print("2. Modo interactivo")
        print("3. Ejecutar test específico")
        print("4. Salir")

        try:
            opcion = input("\nSelecciona una opción (1-4): ").strip()

            if opcion == '1':
                debugger.ejecutar_todos_los_tests()

            elif opcion == '2':
                debugger.test_interactivo()

            elif opcion == '3':
                print("\nTests disponibles:")
                for i, nombre in enumerate(debugger.casos_test.keys(), 1):
                    print(f"  {i}. {nombre}")

                try:
                    test_num = int(input("\nNúmero de test: ")) - 1
                    test_names = list(debugger.casos_test.keys())
                    if 0 <= test_num < len(test_names):
                        nombre = test_names[test_num]
                        cartas_def = debugger.casos_test[nombre]
                        debugger.ejecutar_test_individual(nombre, cartas_def)
                    else:
                        print("❌ Número inválido")
                except ValueError:
                    print("❌ Introduce un número válido")

            elif opcion == '4':
                print("👋 ¡Hasta luego!")
                break

            else:
                print("❌ Opción inválida")

        except KeyboardInterrupt:
            print("\n👋 ¡Hasta luego!")
            break

if __name__ == '__main__':
    main()
