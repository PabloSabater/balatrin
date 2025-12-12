"""
Pantallas completas del juego
"""
import pygame
import sys
import os
import json
from .botones import BotonRenderer

class MenuScreen:
    """Pantalla de selección de baraja"""

    @staticmethod
    def mostrar_selector_baraja(screen, barajas):
        """Muestra la pantalla de inicio y permite seleccionar una baraja"""
        clock = pygame.time.Clock()
        font_titulo = pygame.font.Font(None, 80)
        font_baraja = pygame.font.Font(None, 40)
        font_info = pygame.font.Font(None, 28)
        font_desc = pygame.font.Font(None, 26)
        seleccion = 0
        seleccion_anim = 0.0  # Para animación suave
        velocidad_anim = 0.18  # Velocidad de interpolación

        colores_placeholder = {
            "Azul": (60, 120, 255),
            "Red": (220, 60, 60),
            "Azul Oscuro": (30, 40, 90),
            "Rojo Oscuro": (90, 30, 30),
            "Picas/Corazones": (120, 120, 120),
        }

        # Precargar imágenes de barajas
        imagenes_barajas = []
        for baraja in barajas:
            deck_img = None
            if 'deck_png' in baraja:
                ruta_img = os.path.join(os.path.dirname(__file__), '..', '..', 'assets', 'decks', baraja['deck_png'])
                if os.path.exists(ruta_img):
                    try:
                        img = pygame.image.load(ruta_img)
                        deck_img = pygame.transform.smoothscale(img, (120, 160))
                    except:
                        deck_img = None
            imagenes_barajas.append(deck_img)

        while True:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_RIGHT:
                        seleccion = (seleccion + 1) % len(barajas)
                    elif event.key == pygame.K_LEFT:
                        seleccion = (seleccion - 1) % len(barajas)
                    elif event.key in (pygame.K_RETURN, pygame.K_SPACE):
                        return barajas[seleccion]

            # Animación suave del carrusel
            seleccion_anim += (seleccion - seleccion_anim) * velocidad_anim

            # Dibujar fondo
            screen.fill((31, 93, 58))

            # Título
            titulo = font_titulo.render('BALATRO', True, (255, 255, 255))
            screen.blit(titulo, (screen.get_width()//2 - titulo.get_width()//2, 80))

            # Instrucciones
            info = font_info.render('Elige una baraja con ← → y pulsa ENTER', True, (220, 220, 220))
            screen.blit(info, (screen.get_width()//2 - info.get_width()//2, 180))

            # Parámetros visuales
            espacio = 550  # separación horizontal
            y_base = 350
            ancho_dorso, alto_dorso = 120, 160
            x_centro = screen.get_width()//3
            total_barajas = len(barajas)

            # Carrusel: la seleccionada siempre en el centro EXACTO
            for i, baraja in enumerate(barajas):
                x = int(x_centro + (i - seleccion_anim) * espacio)
                y = y_base
                deck_img = imagenes_barajas[i]
                rect = pygame.Rect(x - ancho_dorso//2, y, ancho_dorso, alto_dorso)

                if deck_img is not None:
                    screen.blit(deck_img, rect)
                    if int(round(seleccion_anim)) == i:
                        pygame.draw.rect(screen, (255,255,255), rect, 6, border_radius=18)
                    else:
                        pygame.draw.rect(screen, (180,180,180), rect, 2, border_radius=12)
                else:
                    color_deck = colores_placeholder.get(baraja['nombre'], (120, 120, 120))
                    if int(round(seleccion_anim)) == i:
                        pygame.draw.rect(screen, color_deck, rect, border_radius=18)
                        pygame.draw.rect(screen, (255,255,255), rect, 6, border_radius=18)
                    else:
                        pygame.draw.rect(screen, color_deck, rect, border_radius=12)
                        pygame.draw.rect(screen, (180,180,180), rect, 2, border_radius=12)

                nombre = font_baraja.render(baraja['nombre'], True, (255, 215, 0) if int(round(seleccion_anim))==i else (200,200,200))
                screen.blit(nombre, (x - nombre.get_width()//2, y + alto_dorso + 10))

            # Mostrar detalles a la derecha de la baraja seleccionada
            sel_idx = int(round(seleccion_anim))
            baraja = barajas[sel_idx]
            x_detalle = x_centro + ancho_dorso//2 + 100  # Más espacio a la derecha
            y_detalle = y_base
            detalles = f"Manos: {baraja['manos_iniciales']}  Desc: {baraja['descartes_por_mano']}  Jokers: {baraja['espacios_joker']}"
            detalles_text = font_info.render(detalles, True, (255, 255, 255))

            # Renderizar descripción con saltos de línea
            descripcion = baraja.get('descripcion', '')
            lineas_descripcion = descripcion.split('\n')

            screen.blit(detalles_text, (x_detalle, y_detalle))

            # Renderizar cada línea de la descripción por separado
            y_desc = y_detalle + 40
            for linea in lineas_descripcion:
                if linea.strip():  # Solo renderizar líneas no vacías
                    desc_text = font_desc.render(linea.strip(), True, (220, 220, 220))
                    screen.blit(desc_text, (x_detalle, y_desc))
                    y_desc += font_desc.get_height() + 2  # Pequeño espacio entre líneas

            pygame.display.flip()
            clock.tick(60)


class EndGameScreen:
    """Pantalla de fin de juego"""

    @staticmethod
    def mostrar_pantalla_fin_juego(screen, gestor_partida):
        """Dibuja la pantalla de fin de juego (victoria o derrota)"""
        # Overlay semi-transparente
        overlay = pygame.Surface((1200, 800))
        overlay.set_alpha(180)
        overlay.fill((0, 0, 0))
        screen.blit(overlay, (0, 0))

        # Panel central
        panel_width = 600
        panel_height = 400
        panel_x = (1200 - panel_width) // 2
        panel_y = (800 - panel_height) // 2

        # Fondo del panel
        panel_rect = pygame.Rect(panel_x, panel_y, panel_width, panel_height)
        pygame.draw.rect(screen, (30, 30, 40), panel_rect)
        pygame.draw.rect(screen, (100, 150, 200), panel_rect, 4)

        info_partida = gestor_partida.get_info_partida()

        # Determinar si es victoria o derrota
        if gestor_partida.partida_ganada():
            # Victoria
            titulo_color = (255, 215, 0)  # Dorado
            titulo_text = "¡VICTORIA!"
            mensaje_text = f"¡Objetivo alcanzado!"
        else:
            # Derrota
            titulo_color = (220, 20, 60)  # Rojo
            titulo_text = "PARTIDA TERMINADA"
            mensaje_text = "Sin manos restantes"

        # Título principal
        font_grande = pygame.font.Font(None, 72)
        titulo_surface = font_grande.render(titulo_text, True, titulo_color)
        titulo_rect = titulo_surface.get_rect(centerx=panel_x + panel_width//2, y=panel_y + 40)
        screen.blit(titulo_surface, titulo_rect)

        # Mensaje
        font_mediano = pygame.font.Font(None, 36)
        mensaje_surface = font_mediano.render(mensaje_text, True, (255, 255, 255))
        mensaje_rect = mensaje_surface.get_rect(centerx=panel_x + panel_width//2, y=panel_y + 120)
        screen.blit(mensaje_surface, mensaje_rect)

        # Score final
        score_text = f"SCORE FINAL: {info_partida['score_total']}"
        score_surface = font_mediano.render(score_text, True, (255, 255, 100))
        score_rect = score_surface.get_rect(centerx=panel_x + panel_width//2, y=panel_y + 170)
        screen.blit(score_surface, score_rect)

        # Objetivo (si existe)
        if info_partida['objetivo_score']:
            font_info = pygame.font.Font(None, 20)
            objetivo_text = f"Objetivo: {info_partida['objetivo_score']}"
            objetivo_surface = font_info.render(objetivo_text, True, (200, 200, 200))
            objetivo_rect = objetivo_surface.get_rect(centerx=panel_x + panel_width//2, y=panel_y + 200)
            screen.blit(objetivo_surface, objetivo_rect)

        # Botón "Nueva Partida"
        boton_width = 200
        boton_height = 50
        boton_x = panel_x + (panel_width - boton_width) // 2
        boton_y = panel_y + 280

        mouse_x, mouse_y = pygame.mouse.get_pos()
        boton_rect = pygame.Rect(boton_x, boton_y, boton_width, boton_height)
        hover_nueva_partida = boton_rect.collidepoint(mouse_x, mouse_y)

        BotonRenderer.dibujar_boton_grande(screen, "NUEVA PARTIDA", boton_x, boton_y, boton_width, boton_height,
                            True, True, hover_nueva_partida, "azul")

        # Instrucciones
        font_pequeno = pygame.font.Font(None, 24)
        instruccion_text = "Presiona ESPACIO o haz clic en el botón para nueva partida"
        instruccion_surface = font_pequeno.render(instruccion_text, True, (180, 180, 180))
        instruccion_rect = instruccion_surface.get_rect(centerx=panel_x + panel_width//2, y=panel_y + 350)
        screen.blit(instruccion_surface, instruccion_rect)

        return boton_rect


class SummaryScreen:
    """Pantalla de resumen al completar un blind"""

    @staticmethod
    def mostrar_pantalla_resumen(screen, gestor_partida, score_conseguido, manos_no_gastadas):
        """
        Muestra la pantalla de resumen con recompensas al completar un blind
        Retorna: 'continuar', 'menu' o None (si no se seleccionó nada)
        """
        # Overlay semi-transparente
        overlay = pygame.Surface((1200, 800))
        overlay.set_alpha(180)
        overlay.fill((0, 0, 0))
        screen.blit(overlay, (0, 0))

        # Panel central más grande
        panel_width = 700
        panel_height = 500
        panel_x = (1200 - panel_width) // 2
        panel_y = (800 - panel_height) // 2

        # Fondo del panel
        panel_rect = pygame.Rect(panel_x, panel_y, panel_width, panel_height)
        pygame.draw.rect(screen, (30, 30, 40), panel_rect)
        pygame.draw.rect(screen, (255, 215, 0), panel_rect, 4)  # Borde dorado

        # Obtener información del blind actual
        info_blind = gestor_partida.get_info_blind_actual()
        if not info_blind:
            # Fallback si no hay información del blind
            info_blind = {
                'nombre': 'Small Blind',
                'ante': 1,
                'progreso_ante': '1/3',
                'dinero_total': 0
            }

        dinero_anterior = gestor_partida.gestor_blinds.dinero

        # Calcular recompensas
        recompensa_blind = gestor_partida.gestor_blinds.blind_actual.recompensa_dinero
        recompensa_manos = manos_no_gastadas  # +1 por cada mano no gastada
        dinero_antes_interes = dinero_anterior + recompensa_blind + recompensa_manos
        interes = dinero_antes_interes // 5  # +1 por cada 5 monedas
        dinero_total = dinero_antes_interes + interes

        # Fuentes
        font_titulo = pygame.font.Font(None, 64)
        font_subtitulo = pygame.font.Font(None, 36)
        font_texto = pygame.font.Font(None, 28)
        font_boton = pygame.font.Font(None, 32)

        # Título
        titulo_text = "¡BLIND COMPLETADO!"
        titulo_surface = font_titulo.render(titulo_text, True, (255, 215, 0))
        titulo_rect = titulo_surface.get_rect(centerx=panel_x + panel_width//2, y=panel_y + 30)
        screen.blit(titulo_surface, titulo_rect)

        # Información del blind
        blind_info_text = f"{info_blind['nombre']} - Ante {info_blind['ante']}"
        blind_surface = font_subtitulo.render(blind_info_text, True, (255, 255, 255))
        blind_rect = blind_surface.get_rect(centerx=panel_x + panel_width//2, y=panel_y + 90)
        screen.blit(blind_surface, blind_rect)

        # Score conseguido
        score_text = f"Score conseguido: {score_conseguido}"
        score_surface = font_texto.render(score_text, True, (255, 255, 100))
        score_rect = score_surface.get_rect(centerx=panel_x + panel_width//2, y=panel_y + 130)
        screen.blit(score_surface, score_rect)

        # Separador
        y_recompensas = panel_y + 170
        pygame.draw.line(screen, (100, 100, 100),
                        (panel_x + 50, y_recompensas),
                        (panel_x + panel_width - 50, y_recompensas), 2)

        # Recompensas
        recompensas_titulo = font_subtitulo.render("RECOMPENSAS", True, (255, 215, 0))
        recompensas_rect = recompensas_titulo.get_rect(centerx=panel_x + panel_width//2, y=y_recompensas + 10)
        screen.blit(recompensas_titulo, recompensas_rect)

        y_linea = y_recompensas + 50

        # Recompensa del blind
        recompensa_blind_text = f"+ ${recompensa_blind} (Recompensa del blind)"
        recompensa_surface = font_texto.render(recompensa_blind_text, True, (100, 255, 100))
        screen.blit(recompensa_surface, (panel_x + 80, y_linea))
        y_linea += 30

        # Recompensa por manos no gastadas
        if manos_no_gastadas > 0:
            manos_text = f"+ ${recompensa_manos} (Manos no gastadas: {manos_no_gastadas})"
            manos_surface = font_texto.render(manos_text, True, (100, 255, 100))
            screen.blit(manos_surface, (panel_x + 80, y_linea))
            y_linea += 30

        # Interés
        if interes > 0:
            interes_text = f"+ ${interes} (Interés: ${dinero_antes_interes} ÷ 5)"
            interes_surface = font_texto.render(interes_text, True, (100, 255, 100))
            screen.blit(interes_surface, (panel_x + 80, y_linea))
            y_linea += 30

        # Separador
        pygame.draw.line(screen, (100, 100, 100),
                        (panel_x + 80, y_linea + 10),
                        (panel_x + panel_width - 80, y_linea + 10), 2)

        # Total
        total_text = f"TOTAL: ${dinero_total}"
        total_surface = font_subtitulo.render(total_text, True, (255, 255, 0))
        total_rect = total_surface.get_rect(centerx=panel_x + panel_width//2, y=y_linea + 25)
        screen.blit(total_surface, total_rect)

        # Botones
        mouse_x, mouse_y = pygame.mouse.get_pos()

        # Botón "Continuar"
        boton_width = 180
        boton_height = 50
        boton_continuar_x = panel_x + 100
        boton_continuar_y = panel_y + 400

        boton_continuar_rect = pygame.Rect(boton_continuar_x, boton_continuar_y, boton_width, boton_height)
        hover_continuar = boton_continuar_rect.collidepoint(mouse_x, mouse_y)

        BotonRenderer.dibujar_boton_grande(screen, "CONTINUAR", boton_continuar_x, boton_continuar_y,
                                          boton_width, boton_height, True, True, hover_continuar, "verde")

        # Botón "Volver al Menú"
        boton_menu_x = panel_x + panel_width - 280
        boton_menu_y = panel_y + 400

        boton_menu_rect = pygame.Rect(boton_menu_x, boton_menu_y, boton_width, boton_height)
        hover_menu = boton_menu_rect.collidepoint(mouse_x, mouse_y)

        BotonRenderer.dibujar_boton_grande(screen, "VOLVER AL MENÚ", boton_menu_x, boton_menu_y,
                                          boton_width, boton_height, True, True, hover_menu, "rojo")

        # Instrucciones
        font_pequeno = pygame.font.Font(None, 20)
        instruccion_text = "Selecciona una opción para continuar"
        instruccion_surface = font_pequeno.render(instruccion_text, True, (180, 180, 180))
        instruccion_rect = instruccion_surface.get_rect(centerx=panel_x + panel_width//2, y=panel_y + 470)
        screen.blit(instruccion_surface, instruccion_rect)

        return boton_continuar_rect, boton_menu_rect, dinero_total
