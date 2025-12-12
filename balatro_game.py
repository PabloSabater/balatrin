import pygame
import sys
import json
import os
from src.core import Carta
from src.utils import GestorMano
from src.game import GestorPartida
from src.ui.screens import MenuScreen, EndGameScreen, SummaryScreen
from src.ui.components import CartaRenderer, AreaRenderer
from src.ui.botones import BotonRenderer
from src.ui.paneles import ScoringPanel, MazoPanel, BlindPanel, ManoPanel, EstadoJuegoPanel, DescartesVisuales
from src.ui.layout import ButtonLayout
from src.ui.efectos_visuales import EfectosVisuales, AnimacionCartas, TransicionesUI

# Cargar barajas desde JSON
with open(os.path.join(os.path.dirname(__file__), 'barajas.json'), 'r', encoding='utf-8') as f:
    BARAJAS = json.load(f)

def crear_mano_inicial(tamano_mano=8, palos=None):
    """Crea una mano inicial de N cartas aleatorias con los palos indicados"""
    import random
    mazo = Carta.crear_mazo_completo(palos)
    random.shuffle(mazo)
    return mazo[:tamano_mano], mazo[tamano_mano:]  # N cartas para la mano, resto para robar

def main():
    pygame.init()
    icono = pygame.image.load("assets/jokers/lucky_icon.png")
    pygame.display.set_icon(icono)
    screen = pygame.display.set_mode((1200, 800))
    pygame.display.set_caption('El Balatro que tenemos en casa')
    clock = pygame.time.Clock()
    verde_tapete = (31, 93, 58)

    # Pantalla de selección de baraja usando la clase modularizada
    baraja_seleccionada = MenuScreen.mostrar_selector_baraja(screen, BARAJAS)
    tamano_mano = baraja_seleccionada.get("tamano_mano", 8)
    palos = baraja_seleccionada.get("tipos_cartas", None)

    # Configuración inicial del gestor de partida
    gestor_partida = GestorPartida(manos_iniciales=baraja_seleccionada["manos_iniciales"],
                                   descartes_por_mano=baraja_seleccionada["descartes_por_mano"],
                                   usar_blinds=True,
                                   tamano_mano=tamano_mano,
                                   palos=palos)

    # GestorMano trabajará con las cartas del gestor de partida
    mano_actual = gestor_partida.obtener_mano_actual()
    gestor = GestorMano(mano_actual, baraja_seleccionada["descartes_por_mano"])
    gestor.aplicar_ordenacion()

    # Inicializar sistemas visuales mejorados
    efectos_visuales = EfectosVisuales()
    transiciones = TransicionesUI()
    tiempo_juego = 0

    # Estado de la interfaz
    mensaje_estado = "¡Bienvenido a Balatro!"
    tiempo_mensaje = 0
    mostrar_resumen = False
    score_blind_completado = 0
    manos_no_gastadas_resumen = 0

    # Fuentes
    font_titulo = pygame.font.Font(None, 48)
    font_info = pygame.font.Font(None, 20)

    while True:
        tiempo_juego += 1

        # Actualizar sistemas visuales
        efectos_visuales.actualizar()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if event.type == pygame.KEYDOWN:
                # Si la partida terminó, permitir reiniciar con ESPACIO
                if gestor_partida.partida_terminada() and event.key == pygame.K_SPACE:
                    # Volver al selector de baraja
                    baraja_seleccionada = MenuScreen.mostrar_selector_baraja(screen, BARAJAS)
                    tamano_mano = baraja_seleccionada.get("tamano_mano", 8)
                    palos = baraja_seleccionada.get("tipos_cartas", None)

                    # Crear nuevo gestor de partida
                    gestor_partida = GestorPartida(manos_iniciales=baraja_seleccionada["manos_iniciales"],
                                                   descartes_por_mano=baraja_seleccionada["descartes_por_mano"],
                                                   usar_blinds=True,
                                                   tamano_mano=tamano_mano,
                                                   palos=palos)

                    # Reinicializar gestor de mano
                    mano_actual = gestor_partida.obtener_mano_actual()
                    gestor = GestorMano(mano_actual, baraja_seleccionada["descartes_por_mano"])
                    gestor.aplicar_ordenacion()

                    # Reinicializar efectos visuales
                    efectos_visuales = EfectosVisuales()
                    transiciones = TransicionesUI()

                    mensaje_estado = "¡Nueva partida iniciada!"
                    tiempo_mensaje = pygame.time.get_ticks()

                elif not gestor_partida.partida_terminada():
                    # Teclas de selección de cartas (1-8)
                    for i in range(8):
                        if event.key == pygame.K_1 + i:
                            if not gestor.alternar_seleccion(i) and len(gestor.obtener_cartas_seleccionadas()) >= 5:
                                mensaje_estado = "Máximo 5 cartas seleccionadas"
                                tiempo_mensaje = pygame.time.get_ticks()
                                efectos_visuales.animar_panel_warning("cartas", 30)

                    # Teclas de ordenación
                    if event.key == pygame.K_q:
                        gestor.cambiar_ordenacion('valor')
                    elif event.key == pygame.K_w:
                        gestor.cambiar_ordenacion('palo')

                    # Jugar mano
                    elif event.key == pygame.K_SPACE:
                        print("DEBUG: Tecla ESPACIO presionada")
                        cartas_seleccionadas = gestor.obtener_cartas_seleccionadas()
                        print(f"DEBUG: Cartas seleccionadas: {len(cartas_seleccionadas)}")
                        if cartas_seleccionadas:
                            print("DEBUG: Llamando a gestor_partida.jugar_mano()")
                            resultado = gestor_partida.jugar_mano(cartas_seleccionadas)
                            print(f"DEBUG: Resultado de jugar_mano: {resultado}")
                            if resultado['exito']:
                                print("DEBUG: ¡Mano exitosa! Creando efectos visuales...")
                                # Crear efectos visuales
                                efectos_visuales.crear_efecto_mano_completada(600, 400, resultado['tipo_mano'])
                                efectos_visuales.crear_efecto_score(600, 300, resultado['puntuacion_total'])
                                efectos_visuales.animar_panel_success("score", 60)

                                # Mensaje base de la jugada
                                mensaje_base = f"¡{resultado['tipo_mano'].replace('_', ' ').title()}! +{resultado['puntuacion_total']} puntos"

                                # Si se alcanzó el objetivo
                                if resultado.get('objetivo_alcanzado', False):
                                    mensaje_estado = mensaje_base + " - ¡OBJETIVO ALCANZADO!"
                                    score_blind_completado = gestor_partida.score_total
                                    manos_no_gastadas_resumen = gestor_partida.manos_restantes
                                    mostrar_resumen = True
                                    efectos_visuales.crear_efecto_blind_completado(600, 400)
                                else:
                                    mensaje_estado = mensaje_base

                                tiempo_mensaje = pygame.time.get_ticks()

                                # Obtener nueva mano si es necesario
                                if not resultado.get('objetivo_alcanzado', False):
                                    mano_actual = gestor_partida.obtener_mano_actual()
                                    gestor = GestorMano(mano_actual, baraja_seleccionada["descartes_por_mano"])
                                    gestor.aplicar_ordenacion()
                            else:
                                print(f"DEBUG: Mano falló. Error: {resultado.get('error', 'Sin error especificado')}")
                                mensaje_estado = resultado.get('error', 'Error al jugar la mano')
                                tiempo_mensaje = pygame.time.get_ticks()
                                efectos_visuales.animar_panel_warning("error", 45)
                        else:
                            print("DEBUG: No hay cartas seleccionadas")

                    # Descartar cartas
                    elif event.key == pygame.K_d:
                        cartas_seleccionadas = gestor.obtener_cartas_seleccionadas()
                        if cartas_seleccionadas and gestor_partida.puede_descartar():
                            resultado = gestor_partida.descartar_cartas(cartas_seleccionadas)
                            if resultado['exito']:
                                mensaje_estado = f"Descartadas {len(cartas_seleccionadas)} cartas"
                                tiempo_mensaje = pygame.time.get_ticks()
                                efectos_visuales.animar_panel_success("descartes", 30)

                                # Actualizar gestor de mano
                                mano_actual = gestor_partida.obtener_mano_actual()
                                gestor = GestorMano(mano_actual, baraja_seleccionada["descartes_por_mano"])
                                gestor.aplicar_ordenacion()
                            else:
                                mensaje_estado = resultado['error']
                                tiempo_mensaje = pygame.time.get_ticks()
                                efectos_visuales.animar_panel_warning("descartes", 30)

            # Manejar clics del mouse en pantalla de fin de juego
            if event.type == pygame.MOUSEBUTTONDOWN and gestor_partida.partida_terminada():
                if event.button == 1:  # Click izquierdo
                    # Reiniciar partida (será manejado por la pantalla de fin de juego)
                    baraja_seleccionada = MenuScreen.mostrar_selector_baraja(screen, BARAJAS)
                    tamano_mano = baraja_seleccionada.get("tamano_mano", 8)
                    palos = baraja_seleccionada.get("tipos_cartas", None)

                    gestor_partida = GestorPartida(manos_iniciales=baraja_seleccionada["manos_iniciales"],
                                                   descartes_por_mano=baraja_seleccionada["descartes_por_mano"],
                                                   usar_blinds=True,
                                                   tamano_mano=tamano_mano,
                                                   palos=palos)

                    mano_actual = gestor_partida.obtener_mano_actual()
                    gestor = GestorMano(mano_actual, baraja_seleccionada["descartes_por_mano"])
                    gestor.aplicar_ordenacion()
                    mensaje_estado = "¡Nueva partida iniciada!"
                    tiempo_mensaje = pygame.time.get_ticks()

            # Manejar clics del mouse en pantalla de resumen
            if event.type == pygame.MOUSEBUTTONUP and mostrar_resumen and event.button == 1:
                mouse_x, mouse_y = event.pos
                # Los clics de la pantalla de resumen se manejarán después del renderizado
                pass

            # Manejar MOUSEDOWN para efectos de pulsación (solo si no estamos en resumen o fin de juego)
            if event.type == pygame.MOUSEBUTTONDOWN and not mostrar_resumen and not gestor_partida.partida_terminada() and event.button == 1:
                mouse_x, mouse_y = event.pos
                rects = ButtonLayout.get_button_rects()
                cartas_seleccionadas = gestor.obtener_cartas_seleccionadas()

                # Verificar si se pulsó un botón y activar efecto visual
                if rects['play'].collidepoint(mouse_x, mouse_y) and len(cartas_seleccionadas) > 0:
                    ButtonLayout.set_boton_pulsado('play', True)
                elif rects['descarte'].collidepoint(mouse_x, mouse_y) and len(cartas_seleccionadas) > 0 and gestor_partida.puede_descartar():
                    ButtonLayout.set_boton_pulsado('descarte', True)

            # Manejar MOUSEUP para acciones (solo si no estamos en resumen o fin de juego)
            if event.type == pygame.MOUSEBUTTONUP and not mostrar_resumen and not gestor_partida.partida_terminada() and event.button == 1:
                mouse_x, mouse_y = event.pos

                # Resetear estados de pulsación
                ButtonLayout.reset_botones_pulsados()

                # Ejecutar la acción del botón
                resultado = ButtonLayout.manejar_click_botones(event.pos, gestor_partida, gestor, baraja_seleccionada, efectos_visuales)

                if resultado['accion']:
                    mensaje_estado = resultado['mensaje']
                    tiempo_mensaje = pygame.time.get_ticks()

                    # Revisar si se alcanzó el objetivo
                    if resultado.get('objetivo_alcanzado', False):
                        score_blind_completado = gestor_partida.score_total
                        manos_no_gastadas_resumen = gestor_partida.manos_restantes
                        mostrar_resumen = True

                    # Actualizar mano si es necesario
                    if resultado['actualizar_mano']:
                        mano_actual = gestor_partida.obtener_mano_actual()
                        gestor = GestorMano(mano_actual, baraja_seleccionada["descartes_por_mano"])
                        gestor.aplicar_ordenacion()
                else:
                    # Selección de cartas con el mouse (solo si no se hizo clic en botones)
                    area_x, area_y = 280, 480
                    cartas = gestor.obtener_cartas()

                    for i, carta in enumerate(cartas):
                        x = area_x + 20 + i * 70
                        y = area_y + 40
                        carta_rect = pygame.Rect(x, y, 80, 120)
                        if carta_rect.collidepoint(mouse_x, mouse_y):
                            if not gestor.alternar_seleccion(i) and len(gestor.obtener_cartas_seleccionadas()) >= 5:
                                mensaje_estado = "Máximo 5 cartas seleccionadas"
                                tiempo_mensaje = pygame.time.get_ticks()
                            break

        # Obtener posición actual del mouse para efectos hover
        mouse_x, mouse_y = pygame.mouse.get_pos()

        # Variables para pantalla de resumen
        boton_continuar_rect = None
        boton_menu_rect = None

        # Verificar si necesitamos mostrar la pantalla de resumen
        if mostrar_resumen:
            # Dibujar fondo del juego primero
            screen.fill(verde_tapete)

            # UI principal del juego (como fondo)
            titulo = font_titulo.render('Balatrin', True, (255, 255, 255))
            screen.blit(titulo, (50, 30))

            info_partida = gestor_partida.get_info_partida()
            info_text = f"Ante {info_partida['ante']} | Manos: {info_partida['manos_restantes']} | Descartes: {info_partida['descartes_restantes']} | Score: {info_partida['score_total']}"
            info_surface = font_info.render(info_text, True, (255, 255, 255))
            screen.blit(info_surface, (50, 80))

            # Mostrar pantalla de resumen y obtener rectángulos de botones
            boton_continuar_rect, boton_menu_rect, dinero_total = SummaryScreen.mostrar_pantalla_resumen(
                screen, gestor_partida, score_blind_completado, manos_no_gastadas_resumen
            )

            # Manejar clics en los botones de resumen (dentro del renderizado para tener acceso a los rectángulos)
            # Buscar si hubo un clic en el último evento procesado
            for event_resumen in pygame.event.get():
                if event_resumen.type == pygame.MOUSEBUTTONUP and event_resumen.button == 1:
                    click_x, click_y = event_resumen.pos

                    if boton_continuar_rect and boton_continuar_rect.collidepoint(click_x, click_y):
                        # Aplicar recompensas completas y avanzar al siguiente blind
                        gestor_partida.gestor_blinds.aplicar_recompensas_completas(manos_no_gastadas_resumen)
                        gestor_partida.siguiente_blind()

                        # Reinicializar gestor de mano para el nuevo blind
                        mano_actual = gestor_partida.obtener_mano_actual()
                        gestor = GestorMano(mano_actual, baraja_seleccionada["descartes_por_mano"])
                        gestor.aplicar_ordenacion()

                        # Resetear estado de resumen
                        mostrar_resumen = False
                        mensaje_estado = f"¡Nuevo blind iniciado! {gestor_partida.get_info_blind_actual()['nombre']}"
                        tiempo_mensaje = pygame.time.get_ticks()

                    elif boton_menu_rect and boton_menu_rect.collidepoint(click_x, click_y):
                        # Volver al menú de selección de baraja
                        baraja_seleccionada = MenuScreen.mostrar_selector_baraja(screen, BARAJAS)
                        tamano_mano = baraja_seleccionada.get("tamano_mano", 8)
                        palos = baraja_seleccionada.get("tipos_cartas", None)

                        gestor_partida = GestorPartida(manos_iniciales=baraja_seleccionada["manos_iniciales"],
                                                       descartes_por_mano=baraja_seleccionada["descartes_por_mano"],
                                                       usar_blinds=True,
                                                       tamano_mano=tamano_mano,
                                                       palos=palos)

                        mano_actual = gestor_partida.obtener_mano_actual()
                        gestor = GestorMano(mano_actual, baraja_seleccionada["descartes_por_mano"])
                        gestor.aplicar_ordenacion()

                        # Resetear estado
                        mostrar_resumen = False
                        mensaje_estado = "¡Nueva partida iniciada!"
                        tiempo_mensaje = pygame.time.get_ticks()

        # Definir variables de estado de botones para el renderizado
        cartas_seleccionadas = gestor.obtener_cartas_seleccionadas()
        tiene_cartas_seleccionadas = len(cartas_seleccionadas) > 0
        puede_descartar = gestor_partida.puede_descartar()

        # Dibujar fondo SOLO si no estamos en resumen (para evitar sobrescribir la pantalla de resumen)
        if not mostrar_resumen:
            screen.fill(verde_tapete)

        # Condición modificada: mostrar fin de juego solo si se agotaron las manos SIN alcanzar el objetivo
        if gestor_partida.manos_restantes <= 0 and not gestor_partida.verificar_objetivo_cumplido():
            # Mostrar pantalla de fin de juego usando la clase modularizada
            EndGameScreen.mostrar_pantalla_fin_juego(screen, gestor_partida)
        elif mostrar_resumen:
            # La pantalla de resumen ya se dibujó arriba
            pass
        else:
            # UI principal del juego MEJORADA

            # Título con efectos
            titulo = font_titulo.render('BALATRO', True, (255, 255, 255))
            screen.blit(titulo, (50, 30))

            # NUEVO: Panel de estado principal unificado
            info_partida = gestor_partida.get_info_partida()
            EstadoJuegoPanel.dibujar_panel_estado_principal(screen, info_partida, x=280, y=30)

            # Panel de información de la mano (lado izquierdo)
            cartas_seleccionadas = gestor.obtener_cartas_seleccionadas()
            mano_poker = gestor.evaluar_mano_seleccionada()
            ManoPanel.dibujar_panel_mano(screen, mano_poker, cartas_seleccionadas, 50, 200)

            # Panel de blind (lado derecho)
            BlindPanel.dibujar_panel_blind(screen, info_partida, 950, 200)

            # Área de cartas con efectos visuales mejorados
            area_x, area_y = 280, 480
            area_ancho, area_alto = 600, 200

            # Dibujar fondo del área de cartas
            AreaRenderer.dibujar_area_mano(screen, area_x, area_y, area_ancho, area_alto)

            # Dibujar cartas con efectos de hover y animaciones
            cartas = gestor.obtener_cartas()
            for i, carta in enumerate(cartas):
                x = area_x + 20 + i * 70
                y = area_y + 40
                seleccionada = i in gestor.indices_seleccionados
                carta_rect = pygame.Rect(x, y, 80, 120)

                # Efectos visuales de carta
                if carta.esPuntuable and seleccionada:
                    AnimacionCartas.efecto_carta_puntuable(screen, carta_rect, tiempo_juego)

                if seleccionada:
                    AnimacionCartas.efecto_carta_seleccionada(screen, carta_rect)

                # Efecto hover
                AnimacionCartas.efecto_hover_carta(screen, carta_rect, (mouse_x, mouse_y))

                # Dibujar carta
                CartaRenderer.dibujar_carta(screen, carta, x, y, seleccionada=seleccionada)

                # Mostrar chips de carta
                if seleccionada and carta.esPuntuable:
                    CartaRenderer.dibujar_chips_carta(screen, carta, x + 60, y - 10)

            # Panel del mazo
            estadisticas_baraja = gestor_partida.gestor_baraja.obtener_estadisticas()
            MazoPanel.dibujar_panel_mazo(screen, baraja_seleccionada,
                                       gestor_partida.gestor_baraja.mazo_disponible,
                                       len(cartas),
                                       estadisticas_baraja['total_cartas'])

            # Botones con estados visuales mejorados
            tiene_cartas_seleccionadas = len(cartas_seleccionadas) > 0
            puede_descartar = gestor_partida.puede_descartar()
            ButtonLayout.dibujar_botones_completos(screen, gestor, (mouse_x, mouse_y),
                                                  tiene_cartas_seleccionadas, puede_descartar)

            # Instrucciones con mejor formato
            instrucciones = [
                "1-8: Seleccionar cartas | ESPACIO: Jugar mano | D: Descartar",
                "Q/W: Ordenar por Valor/Palo | Click: Seleccionar cartas y botones"
            ]

            for i, instruccion in enumerate(instrucciones):
                instr_surface = font_info.render(instruccion, True, (200, 200, 200))
                screen.blit(instr_surface, (50, 750 + i * 20))

            # Mostrar mensaje de estado temporal con efectos
            if tiempo_mensaje > 0 and pygame.time.get_ticks() - tiempo_mensaje < 3000:
                # Color del mensaje basado en el contenido
                color_mensaje = (255, 255, 100)  # Amarillo por defecto
                if "ERROR" in mensaje_estado.upper() or "MÁXIMO" in mensaje_estado.upper():
                    color_mensaje = (255, 100, 100)  # Rojo para errores
                elif "OBJETIVO" in mensaje_estado.upper() or "!" in mensaje_estado:
                    color_mensaje = (100, 255, 100)  # Verde para éxitos

                mensaje_surface = font_info.render(mensaje_estado, True, color_mensaje)
                screen.blit(mensaje_surface, (280, 180))

            # Dibujar efectos visuales
            efectos_visuales.dibujar(screen)

        pygame.display.flip()
        clock.tick(60)

if __name__ == "__main__":
    main()
