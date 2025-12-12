#!/usr/bin/env python3
"""
Script de depuración para la pantalla de resumen
"""
import pygame
import sys
import traceback
from src.game import GestorPartida
from src.ui.screens import SummaryScreen

def debug_pantalla_resumen():
    """Depura la pantalla de resumen de forma aislada"""
    pygame.init()
    screen = pygame.display.set_mode((1200, 800))
    pygame.display.set_caption('Debug Pantalla Resumen')
    clock = pygame.time.Clock()

    # Crear gestor de partida de prueba
    gestor_partida = GestorPartida(manos_iniciales=3, descartes_por_mano=3, usar_blinds=True)

    # Simular que se alcanzó el objetivo
    gestor_partida.score_total = gestor_partida.objetivo_score + 50

    print("=== ESTADO DEL GESTOR DE PARTIDA ===")
    print(f"Score total: {gestor_partida.score_total}")
    print(f"Objetivo score: {gestor_partida.objetivo_score}")
    print(f"Manos restantes: {gestor_partida.manos_restantes}")
    print(f"Objetivo cumplido: {gestor_partida.verificar_objetivo_cumplido()}")
    print(f"Usar blinds: {gestor_partida.usar_blinds}")
    print(f"Gestor blinds existe: {gestor_partida.gestor_blinds is not None}")

    if gestor_partida.gestor_blinds:
        print(f"Blind actual: {gestor_partida.gestor_blinds.blind_actual}")
        print(f"Dinero actual: {gestor_partida.gestor_blinds.dinero}")
        print(f"Ante actual: {gestor_partida.gestor_blinds.ante_actual}")
        print(f"Índice blind: {gestor_partida.gestor_blinds.indice_blind}")

    print("\n=== INFO BLIND ACTUAL ===")
    info_blind = gestor_partida.get_info_blind_actual()
    print(f"Info blind: {info_blind}")

    print("\n=== PROBANDO PANTALLA DE RESUMEN ===")
    score_conseguido = gestor_partida.score_total
    manos_no_gastadas = gestor_partida.manos_restantes

    # Variables de estado
    mostrar_resumen = True
    running = True

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    running = False

        try:
            # Dibujar fondo verde
            screen.fill((31, 93, 58))

            if mostrar_resumen:
                print("Llamando a SummaryScreen.mostrar_pantalla_resumen...")

                # Intentar llamar a la función de resumen
                resultado = SummaryScreen.mostrar_pantalla_resumen(
                    screen, gestor_partida, score_conseguido, manos_no_gastadas
                )

                print(f"Resultado de la función: {resultado}")

                # Si llegamos aquí, la función se ejecutó sin errores
                print("¡La función se ejecutó correctamente!")

                # Agregar un texto de depuración en pantalla
                font = pygame.font.Font(None, 36)
                debug_text = font.render("PANTALLA DE RESUMEN ACTIVA", True, (255, 255, 255))
                screen.blit(debug_text, (50, 50))

        except Exception as e:
            print(f"¡ERROR EN PANTALLA DE RESUMEN!")
            print(f"Tipo de error: {type(e).__name__}")
            print(f"Mensaje: {str(e)}")
            print(f"Traceback:")
            traceback.print_exc()

            # Mostrar error en pantalla
            font = pygame.font.Font(None, 24)
            error_text = font.render(f"ERROR: {str(e)}", True, (255, 100, 100))
            screen.blit(error_text, (50, 50))

            running = False

        pygame.display.flip()
        clock.tick(60)

    pygame.quit()

if __name__ == "__main__":
    debug_pantalla_resumen()
