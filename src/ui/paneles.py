"""
Paneles complejos de información y scoring
"""
import pygame
import os

class ScoringPanel:
    """Panel de desglose de puntuación estilo Balatro"""

    # Colores estilo Balatro
    COLOR_CHIPS = (65, 105, 225)    # Azul royal para chips
    COLOR_MULT = (220, 20, 60)     # Rojo carmesí para multiplicador
    COLOR_X = (255, 255, 255)      # Blanco para la X
    COLOR_TOTAL = (255, 215, 0)    # Dorado para el total
    COLOR_FONDO = (25, 25, 35)     # Fondo oscuro
    COLOR_BORDE = (100, 150, 200)  # Azul claro para bordes
    COLOR_TEXTO = (200, 200, 200)  # Gris claro para texto

    @classmethod
    def dibujar_panel_scoring(cls, screen, mano_poker, cartas_seleccionadas, x, y, ancho=300, alto=120):
        """Dibuja un panel dinámico con el breakdown de scoring estilo Balatro"""
        if not mano_poker or not cartas_seleccionadas:
            return

        # Fondo del panel con estilo Balatro
        panel_rect = pygame.Rect(x, y, ancho, alto)
        pygame.draw.rect(screen, cls.COLOR_FONDO, panel_rect)
        pygame.draw.rect(screen, cls.COLOR_BORDE, panel_rect, 3)

        # Fuentes
        font_titulo = pygame.font.Font(None, 20)
        font_chips = pygame.font.Font(None, 48)     # Grande para chips
        font_mult = pygame.font.Font(None, 48)      # Grande para multiplicador
        font_x = pygame.font.Font(None, 42)         # Para la X
        font_total = pygame.font.Font(None, 40)     # Para el total
        font_breakdown = pygame.font.Font(None, 16) # Para desglose pequeño

        # Obtener valores
        valores_base = mano_poker.VALORES_MANOS.get(mano_poker.tipo_mano, {'chips': 0, 'mult': 1})
        chips_base = valores_base['chips']
        mult_base = valores_base['mult']

        # Calcular chips de cartas SOLO de las cartas puntuables
        chips_cartas = sum(carta.puntaje for carta in cartas_seleccionadas if carta.esPuntuable)
        chips_totales = chips_base + chips_cartas

        # Total final
        total_final = chips_totales * mult_base

        # Título del tipo de mano
        tipo_mano_texto = mano_poker.tipo_mano.replace('_', ' ').title()
        titulo_text = font_titulo.render(tipo_mano_texto.upper(), True, cls.COLOR_TEXTO)
        titulo_rect = titulo_text.get_rect(centerx=x + ancho//2, y=y + 5)
        screen.blit(titulo_text, titulo_rect)

        # Posiciones para el breakdown principal (centrado)
        breakdown_y = y + 30

        # Renderizar textos principales
        chips_text = font_chips.render(str(chips_totales), True, cls.COLOR_CHIPS)
        x_text = font_x.render("×", True, cls.COLOR_X)
        mult_text = font_mult.render(str(mult_base), True, cls.COLOR_MULT)

        # Calcular ancho total para centrar
        total_width = chips_text.get_width() + x_text.get_width() + mult_text.get_width() + 30
        start_x = x + (ancho - total_width) // 2

        # Dibujar chips en azul
        screen.blit(chips_text, (start_x, breakdown_y))

        # Dibujar X en blanco (centrada verticalmente)
        x_pos = start_x + chips_text.get_width() + 15
        x_y_offset = (chips_text.get_height() - x_text.get_height()) // 2
        screen.blit(x_text, (x_pos, breakdown_y + x_y_offset))

        # Dibujar multiplicador en rojo
        mult_pos = x_pos + x_text.get_width() + 15
        screen.blit(mult_text, (mult_pos, breakdown_y))

        # Línea separadora sutil
        line_y = breakdown_y + chips_text.get_height() + 5
        pygame.draw.line(screen, (80, 80, 80),
                         (x + 20, line_y), (x + ancho - 20, line_y), 1)

        # Total en dorado
        total_text = font_total.render(f"= {total_final}", True, cls.COLOR_TOTAL)
        total_rect = total_text.get_rect(centerx=x + ancho//2, y=line_y + 8)
        screen.blit(total_text, total_rect)

        # Desglose pequeño de chips (base + cartas)
        if chips_cartas > 0:
            breakdown_text = f"({chips_base} + {chips_cartas})"
            breakdown_surface = font_breakdown.render(breakdown_text, True, cls.COLOR_CHIPS)
            breakdown_rect = breakdown_surface.get_rect(centerx=start_x + chips_text.get_width()//2,
                                                       y=breakdown_y + chips_text.get_height() + 2)
            screen.blit(breakdown_surface, breakdown_rect)


class MazoPanel:
    """Panel del mazo con dorso y contador"""

    @staticmethod
    def dibujar_panel_mazo(screen, baraja_seleccionada, mazo_restante, cartas_en_mano, total_cartas_mazo):
        """Dibuja el dorso de la baraja seleccionada y el contador de cartas restantes/total"""
        # Cargar imagen del dorso
        deck_img = None
        if 'deck_png' in baraja_seleccionada:
            ruta_img = os.path.join(os.path.dirname(__file__), '..', '..', 'assets', 'decks', baraja_seleccionada['deck_png'])
            if os.path.exists(ruta_img):
                try:
                    img = pygame.image.load(ruta_img)
                    deck_img = pygame.transform.smoothscale(img, (60, 80))
                except:
                    deck_img = None

        # Posición más baja y pequeña
        x = 1100
        y = 550  # A la altura de las cartas

        # Fondo panel
        panel_rect = pygame.Rect(x-10, y-10, 80, 120)
        pygame.draw.rect(screen, (30, 30, 40), panel_rect)
        pygame.draw.rect(screen, (100, 150, 200), panel_rect, 2)

        # Imagen dorso
        if deck_img:
            screen.blit(deck_img, (x, y))

        # Contador de cartas
        font = pygame.font.Font(None, 24)
        texto = f"{len(mazo_restante)}/{total_cartas_mazo}"
        text_surface = font.render(texto, True, (255, 255, 255))
        text_rect = text_surface.get_rect(center=(x+30, y+90))
        screen.blit(text_surface, text_rect)


class BlindPanel:
    """Panel de información de blinds"""

    @staticmethod
    def dibujar_panel_blind(screen, info_blind, x=950, y=200):
        """Dibuja el panel de información del blind actual"""
        if not info_blind:
            return

        ancho = 220
        alto = 120

        # Fondo del panel de blind
        pygame.draw.rect(screen, (25, 25, 35), pygame.Rect(x, y, ancho, alto))
        pygame.draw.rect(screen, (150, 100, 50), pygame.Rect(x, y, ancho, alto), 2)

        # Título del panel
        font_titulo = pygame.font.Font(None, 20)
        blind_titulo = font_titulo.render("BLIND ACTUAL", True, (200, 200, 200))
        screen.blit(blind_titulo, (x + 10, y + 10))

        # Información del blind
        font_blind = pygame.font.Font(None, 18)
        font_blind_grande = pygame.font.Font(None, 24)

        # Nombre del blind
        nombre_blind = font_blind_grande.render(info_blind['blind_nombre'], True, (255, 215, 0))
        screen.blit(nombre_blind, (x + 10, y + 35))

        # Ante y progreso
        ante_text = font_blind.render(f"Ante {info_blind['ante']}", True, (200, 200, 200))
        screen.blit(ante_text, (x + 10, y + 60))

        progreso_text = font_blind.render(f"Progreso: {info_blind['progreso_ante']}", True, (200, 200, 200))
        screen.blit(progreso_text, (x + 10, y + 80))

        # Dinero total
        dinero_text = font_blind.render(f"Dinero: ${info_blind['dinero_total']}", True, (100, 255, 100))
        screen.blit(dinero_text, (x + 10, y + 100))


class ManoPanel:
    """Panel de información de la mano actual"""

    @staticmethod
    def dibujar_panel_mano(screen, mano_actual, cartas_seleccionadas, x=50, y=200):
        """Dibuja el panel de información de la mano actual"""
        ancho = 200
        alto = 300

        # Fondo del panel de información
        pygame.draw.rect(screen, (25, 45, 35), pygame.Rect(x, y, ancho, alto))
        pygame.draw.rect(screen, (100, 150, 100), pygame.Rect(x, y, ancho, alto), 2)

        # Título del panel de información
        font_titulo = pygame.font.Font(None, 24)
        info_titulo = font_titulo.render("MANO ACTUAL", True, (200, 200, 200))
        screen.blit(info_titulo, (x + 10, y + 10))

        # Información de la mano seleccionada
        if mano_actual:
            # Mostrar nombre de la mano
            nombre_mano = mano_actual.tipo_mano.replace('_', ' ').title()
            color_mano = (255, 255, 255)
            if mano_actual.puntuacion_ranking >= 8:
                color_mano = (255, 215, 0)  # Dorado
            elif mano_actual.puntuacion_ranking >= 6:
                color_mano = (192, 192, 192)  # Plateado
            elif mano_actual.puntuacion_ranking >= 4:
                color_mano = (205, 127, 50)  # Bronce

            font_mano = pygame.font.Font(None, 20)
            texto_mano = font_mano.render(nombre_mano, True, color_mano)
            screen.blit(texto_mano, (x + 10, y + 40))

            # Score Breakdown integrado en el panel izquierdo
            ScoringPanel.dibujar_panel_scoring(screen, mano_actual, cartas_seleccionadas,
                                             x + 5, y + 70, ancho - 10, 150)
        else:
            # Mensaje cuando no hay cartas seleccionadas
            font_info = pygame.font.Font(None, 18)
            no_mano_text = font_info.render("Selecciona cartas", True, (150, 150, 150))
            screen.blit(no_mano_text, (x + 10, y + 50))
            no_mano_text2 = font_info.render("para formar", True, (150, 150, 150))
            screen.blit(no_mano_text2, (x + 10, y + 70))
            no_mano_text3 = font_info.render("una mano", True, (150, 150, 150))
            screen.blit(no_mano_text3, (x + 10, y + 90))

        # Contador de cartas seleccionadas
        font_contador = pygame.font.Font(None, 18)
        contador_text = font_contador.render(
            f"Seleccionadas: {len(cartas_seleccionadas)}/5",
            True, (200, 200, 200)
        )
        screen.blit(contador_text, (x + 10, y + 250))


class EstadoJuegoPanel:
    """Panel principal de estado del juego estilo Balatro mejorado"""

    # Colores estilo Balatro
    COLOR_FONDO = (15, 15, 25)
    COLOR_BORDE = (70, 130, 180)
    COLOR_DESCARTE = (255, 100, 100)
    COLOR_MANOS = (100, 255, 150)
    COLOR_SCORE = (255, 215, 0)
    COLOR_OBJETIVO = (200, 200, 255)
    COLOR_PROGRESO_FONDO = (40, 40, 50)
    COLOR_PROGRESO_LLENO = (50, 200, 50)

    @classmethod
    def dibujar_panel_estado_principal(cls, screen, info_partida, x=300, y=50):
        """Dibuja el panel principal de estado con descartes, manos y score objetivo"""
        ancho = 600
        alto = 120

        # Fondo principal con gradiente simulado
        panel_rect = pygame.Rect(x, y, ancho, alto)
        pygame.draw.rect(screen, cls.COLOR_FONDO, panel_rect)
        pygame.draw.rect(screen, cls.COLOR_BORDE, panel_rect, 3, border_radius=15)

        # Sombra interior sutil
        inner_rect = pygame.Rect(x+5, y+5, ancho-10, alto-10)
        pygame.draw.rect(screen, (25, 25, 35), inner_rect, border_radius=12)

        # Fuentes
        font_grande = pygame.font.Font(None, 42)
        font_mediano = pygame.font.Font(None, 32)
        font_pequeno = pygame.font.Font(None, 24)

        # Sección 1: Descartes (izquierda)
        descarte_x = x + 30
        descarte_y = y + 20

        # Icono de descarte (simulado)
        icono_descarte = pygame.Rect(descarte_x, descarte_y, 30, 30)
        pygame.draw.rect(screen, cls.COLOR_DESCARTE, icono_descarte, border_radius=5)
        pygame.draw.rect(screen, (255, 255, 255), icono_descarte, 2, border_radius=5)

        # Texto de descartes
        descarte_texto = font_mediano.render(f"{info_partida['descartes_restantes']}", True, cls.COLOR_DESCARTE)
        screen.blit(descarte_texto, (descarte_x + 40, descarte_y + 5))

        descarte_label = font_pequeno.render("DESCARTES", True, (180, 180, 180))
        screen.blit(descarte_label, (descarte_x, descarte_y + 40))

        # Sección 2: Manos (centro-izquierda)
        manos_x = x + 150
        manos_y = y + 20

        # Icono de manos (simulado)
        icono_manos = pygame.Rect(manos_x, manos_y, 30, 30)
        pygame.draw.rect(screen, cls.COLOR_MANOS, icono_manos, border_radius=5)
        pygame.draw.rect(screen, (255, 255, 255), icono_manos, 2, border_radius=5)

        # Texto de manos
        manos_texto = font_mediano.render(f"{info_partida['manos_restantes']}", True, cls.COLOR_MANOS)
        screen.blit(manos_texto, (manos_x + 40, manos_y + 5))

        manos_label = font_pequeno.render("MANOS", True, (180, 180, 180))
        screen.blit(manos_label, (manos_x, manos_y + 40))

        # Sección 3: Score y objetivo (derecha)
        score_x = x + 280
        score_y = y + 15

        # Score actual
        score_actual = info_partida['score_total']
        score_texto = font_grande.render(f"{score_actual:,}", True, cls.COLOR_SCORE)
        screen.blit(score_texto, (score_x, score_y))

        # Barra de progreso hacia el objetivo
        if info_partida['objetivo_score'] and info_partida['objetivo_score'] > 0:
            objetivo = info_partida['objetivo_score']
            progreso = min(score_actual / objetivo, 1.0)

            # Objetivo texto
            objetivo_texto = font_pequeno.render(f"/ {objetivo:,}", True, cls.COLOR_OBJETIVO)
            screen.blit(objetivo_texto, (score_x + score_texto.get_width() + 10, score_y + 15))

            # Barra de progreso
            barra_x = score_x
            barra_y = score_y + 50
            barra_ancho = 250
            barra_alto = 12

            # Fondo de la barra
            barra_fondo = pygame.Rect(barra_x, barra_y, barra_ancho, barra_alto)
            pygame.draw.rect(screen, cls.COLOR_PROGRESO_FONDO, barra_fondo, border_radius=6)

            # Progreso de la barra
            if progreso > 0:
                progreso_ancho = int(barra_ancho * progreso)
                barra_progreso = pygame.Rect(barra_x, barra_y, progreso_ancho, barra_alto)

                # Color gradual: verde si está cerca, dorado si está completo
                if progreso >= 1.0:
                    color_progreso = (255, 215, 0)  # Dorado
                elif progreso >= 0.8:
                    color_progreso = (255, 255, 100)  # Amarillo
                else:
                    color_progreso = cls.COLOR_PROGRESO_LLENO  # Verde

                pygame.draw.rect(screen, color_progreso, barra_progreso, border_radius=6)

            # Borde de la barra
            pygame.draw.rect(screen, (150, 150, 150), barra_fondo, 2, border_radius=6)

            # Porcentaje
            porcentaje = int(progreso * 100)
            porcentaje_texto = font_pequeno.render(f"{porcentaje}%", True, (200, 200, 200))
            screen.blit(porcentaje_texto, (barra_x + barra_ancho + 10, barra_y - 2))


class DescartesVisuales:
    """Mejoras visuales para el sistema de descartes"""

    @staticmethod
    def dibujar_contador_descartes_mejorado(screen, descartes_restantes, max_descartes, x=50, y=50):
        """Dibuja un contador de descartes más visual y prominente"""
        # Panel de fondo
        ancho_panel = 180
        alto_panel = 80
        panel_rect = pygame.Rect(x, y, ancho_panel, alto_panel)

        # Fondo con gradiente simulado
        pygame.draw.rect(screen, (20, 20, 30), panel_rect, border_radius=10)
        pygame.draw.rect(screen, (255, 100, 100), panel_rect, 3, border_radius=10)

        # Título
        font_titulo = pygame.font.Font(None, 24)
        titulo = font_titulo.render("DESCARTES", True, (255, 255, 255))
        titulo_rect = titulo.get_rect(centerx=x + ancho_panel//2, y=y + 10)
        screen.blit(titulo, titulo_rect)

        # Contador principal
        font_contador = pygame.font.Font(None, 48)
        contador_texto = f"{descartes_restantes}/{max_descartes}"

        # Color basado en cantidad restante
        if descartes_restantes == 0:
            color_contador = (255, 50, 50)  # Rojo si no quedan
        elif descartes_restantes <= 1:
            color_contador = (255, 200, 50)  # Amarillo si quedan pocos
        else:
            color_contador = (100, 255, 100)  # Verde si quedan suficientes

        contador = font_contador.render(contador_texto, True, color_contador)
        contador_rect = contador.get_rect(centerx=x + ancho_panel//2, y=y + 35)
        screen.blit(contador, contador_rect)

        # Indicadores visuales pequeños
        for i in range(max_descartes):
            indicador_x = x + 20 + (i * 25)
            indicador_y = y + alto_panel - 15

            if i < descartes_restantes:
                # Descarte disponible
                pygame.draw.circle(screen, (100, 255, 100), (indicador_x, indicador_y), 6)
            else:
                # Descarte usado
                pygame.draw.circle(screen, (60, 60, 60), (indicador_x, indicador_y), 6)
                pygame.draw.circle(screen, (150, 150, 150), (indicador_x, indicador_y), 6, 2)

