"""
Layout y configuración de botones para la interfaz de usuario
"""
import pygame

class ButtonLayout:
    """Maneja el layout y configuración de todos los botones del juego"""

    # Configuración de dimensiones - Layout estilo Balatro
    # El conjunto completo debe ocupar el mismo ancho que el área de cartas (600px)
    ANCHO_TOTAL_BOTONES = 600    # Mismo ancho que área de cartas
    BTN_ANCHO_GRANDE = 180       # PLAY y DESCARTE proporcionados
    BTN_ALTO = 90                # Más altos para mayor presencia visual
    CAJON_ANCHO = 200            # Cajón de ordenación central
    BTN_ORDENACION_ANCHO = 85    # Cada botón de ordenación dentro del cajón (más pequeños)
    BTN_ORDENACION_ALTO = 35     # Altura más pequeña para los botones de ordenación
    SEPARACION = 20              # Separación entre elementos
    MARGEN_INTERNO = 10          # Margen interno del cajón
    ESPACIO_TITULO = 25          # Espacio para el título "Ordenación"

    # Posición Y de los botones
    Y_BOTON = 690               # Subidos 30px para que no se salgan por abajo

    # Colores del cajón de ordenación
    COLOR_CAJON_FONDO = (40, 40, 50, 120)   # Fondo oscuro con transparencia (alpha 120)
    COLOR_CAJON_BORDE = (100, 120, 150)
    GROSOR_BORDE_CAJON = 2

    # Estado de botones pulsados (para efectos visuales)
    _botones_pulsados = {
        'play': False,
        'descarte': False
    }

    @classmethod
    def get_layout_config(cls, screen_width=1200):
        """Retorna la configuración completa del layout"""
        # Calcular para que coincida exactamente con el área de cartas (280, 480, 600, 200)
        area_cartas_x = 280
        area_cartas_ancho = 600

        # El layout de botones debe ocupar exactamente el mismo ancho que el área de cartas
        total_ancho = cls.ANCHO_TOTAL_BOTONES  # 600px
        inicio_x = area_cartas_x  # Mismo inicio que el área de cartas (280)

        return {
            'total_ancho': total_ancho,
            'inicio_x': inicio_x,
            'y_boton': cls.Y_BOTON,
            'cajon_x': inicio_x + cls.BTN_ANCHO_GRANDE + cls.SEPARACION
        }

    @classmethod
    def get_button_rects(cls, screen_width=1200):
        """Retorna todos los rectángulos de botones para detección de clics"""
        config = cls.get_layout_config(screen_width)

        # Rectángulos de botones
        btn_play = pygame.Rect(config['inicio_x'], config['y_boton'],
                              cls.BTN_ANCHO_GRANDE, cls.BTN_ALTO)

        # Botones de ordenación más pequeños, posicionados debajo del título
        botones_y = config['y_boton'] + cls.ESPACIO_TITULO + cls.MARGEN_INTERNO
        btn_valor = pygame.Rect(config['cajon_x'] + cls.MARGEN_INTERNO,
                               botones_y,
                               cls.BTN_ORDENACION_ANCHO,
                               cls.BTN_ORDENACION_ALTO)

        btn_palo = pygame.Rect(config['cajon_x'] + cls.MARGEN_INTERNO + cls.BTN_ORDENACION_ANCHO + 5,
                              botones_y,
                              cls.BTN_ORDENACION_ANCHO,
                              cls.BTN_ORDENACION_ALTO)

        btn_descarte = pygame.Rect(config['cajon_x'] + cls.CAJON_ANCHO + cls.SEPARACION,
                                  config['y_boton'],
                                  cls.BTN_ANCHO_GRANDE, cls.BTN_ALTO)

        # Rectángulo del cajón completo
        cajon_rect = pygame.Rect(config['cajon_x'], config['y_boton'],
                                cls.CAJON_ANCHO, cls.BTN_ALTO)

        return {
            'play': btn_play,
            'valor': btn_valor,
            'palo': btn_palo,
            'descarte': btn_descarte,
            'cajon': cajon_rect
        }

    @classmethod
    def dibujar_cajon_ordenacion(cls, screen, screen_width=1200):
        """Dibuja el cajón de ordenación (fondo elegante)"""
        config = cls.get_layout_config(screen_width)
        cajon_rect = pygame.Rect(config['cajon_x'], config['y_boton'],
                                cls.CAJON_ANCHO, cls.BTN_ALTO)

        pygame.draw.rect(screen, cls.COLOR_CAJON_FONDO, cajon_rect)
        pygame.draw.rect(screen, cls.COLOR_CAJON_BORDE, cajon_rect, cls.GROSOR_BORDE_CAJON)

        return cajon_rect

    @classmethod
    def set_boton_pulsado(cls, boton, pulsado):
        """Establece el estado de pulsación de un botón"""
        if boton in cls._botones_pulsados:
            cls._botones_pulsados[boton] = pulsado

    @classmethod
    def reset_botones_pulsados(cls):
        """Resetea todos los botones a estado no pulsado"""
        cls._botones_pulsados = {key: False for key in cls._botones_pulsados}

    @classmethod
    def dibujar_botones_completos(cls, screen, gestor, mouse_pos, tiene_cartas_seleccionadas, puede_descartar, screen_width=1200):
        """Dibuja todos los botones con su layout completo estilo Balatro"""
        from .botones import BotonRenderer

        mouse_x, mouse_y = mouse_pos
        rects = cls.get_button_rects(screen_width)
        config = cls.get_layout_config(screen_width)

        # Dibujar cajón de ordenación
        cls.dibujar_cajon_ordenacion(screen, screen_width)

        # Título "Ordenación" en la parte superior del cajón
        font_titulo = pygame.font.Font(None, 20)
        titulo_texto = font_titulo.render("Ordenación", True, (180, 180, 180))
        titulo_x = config['cajon_x'] + cls.CAJON_ANCHO // 2
        titulo_y = config['y_boton'] + 8
        titulo_rect = titulo_texto.get_rect(center=(titulo_x, titulo_y))
        screen.blit(titulo_texto, titulo_rect)

        # Botón PLAY (izquierda) - con efecto de pulsación
        hover_play = rects['play'].collidepoint(mouse_x, mouse_y)
        BotonRenderer.dibujar_boton_play(screen, "PLAY",
                                       rects['play'].x, rects['play'].y,
                                       rects['play'].width, rects['play'].height,
                                       activo=tiene_cartas_seleccionadas,
                                       hover=hover_play,
                                       pulsado=cls._botones_pulsados['play'])

        # Botón de ordenación por valor (Rank) - más pequeño
        hover_valor = rects['valor'].collidepoint(mouse_x, mouse_y)
        BotonRenderer.dibujar_boton_valor(screen, "Rank",
                                        rects['valor'].x, rects['valor'].y,
                                        rects['valor'].width, rects['valor'].height,
                                        activo=(gestor.tipo_ordenacion == 'valor'),
                                        hover=hover_valor)

        # Botón de ordenación por palo (Suit) - más pequeño
        hover_palo = rects['palo'].collidepoint(mouse_x, mouse_y)
        BotonRenderer.dibujar_boton_palo(screen, "Suit",
                                       rects['palo'].x, rects['palo'].y,
                                       rects['palo'].width, rects['palo'].height,
                                       activo=(gestor.tipo_ordenacion == 'palo'),
                                       hover=hover_palo)

        # Botón DESCARTE (derecha) - con efecto de pulsación
        hover_descarte = rects['descarte'].collidepoint(mouse_x, mouse_y)
        BotonRenderer.dibujar_boton_descarte(screen, "DESCARTE",
                                           rects['descarte'].x, rects['descarte'].y,
                                           rects['descarte'].width, rects['descarte'].height,
                                           activo=(tiene_cartas_seleccionadas and puede_descartar),
                                           hover=hover_descarte,
                                           pulsado=cls._botones_pulsados['descarte'])

        return rects

    @classmethod
    def manejar_click_botones(cls, mouse_pos, gestor_partida, gestor_mano, baraja_seleccionada, efectos_visuales=None, screen_width=1200):
        """Maneja los clics en todos los botones y retorna el resultado"""
        mouse_x, mouse_y = mouse_pos
        rects = cls.get_button_rects(screen_width)

        cartas_seleccionadas = gestor_mano.obtener_cartas_seleccionadas()
        tiene_cartas_seleccionadas = len(cartas_seleccionadas) > 0
        puede_descartar = gestor_partida.puede_descartar()

        resultado = {'accion': None, 'exito': False, 'mensaje': '', 'actualizar_mano': False}

        # Verificar clics en cada botón
        if rects['play'].collidepoint(mouse_x, mouse_y) and tiene_cartas_seleccionadas:
            res = gestor_partida.jugar_mano(cartas_seleccionadas)
            if res['exito']:
                # *** AÑADIR EFECTOS VISUALES AQUÍ ***
                if efectos_visuales:
                    efectos_visuales.crear_efecto_mano_completada(600, 400, res['tipo_mano'])
                    efectos_visuales.crear_efecto_score(600, 300, res['puntuacion_total'])
                    efectos_visuales.animar_panel_success("score", 60)

                    # Si se alcanzó el objetivo, crear efecto especial
                    if res.get('objetivo_alcanzado', False):
                        efectos_visuales.crear_efecto_blind_completado(600, 400)

                resultado.update({
                    'accion': 'play',
                    'exito': True,
                    'mensaje': f"¡{res['tipo_mano'].replace('_', ' ').title()}! +{res['puntuacion_total']} puntos",
                    'actualizar_mano': not res.get('objetivo_alcanzado', False),
                    'objetivo_alcanzado': res.get('objetivo_alcanzado', False),
                    'tipo_mano': res['tipo_mano'],  # Añadir para efectos
                    'puntuacion_total': res['puntuacion_total']  # Añadir para efectos
                })
            else:
                # *** EFECTO VISUAL PARA ERROR ***
                if efectos_visuales:
                    efectos_visuales.animar_panel_warning("error", 45)

                resultado.update({
                    'accion': 'play',
                    'exito': False,
                    'mensaje': res['error']
                })

        elif rects['valor'].collidepoint(mouse_x, mouse_y):
            gestor_mano.cambiar_ordenacion('valor')
            resultado.update({
                'accion': 'ordenar_valor',
                'exito': True,
                'mensaje': 'Ordenado por Rank'
            })

        elif rects['palo'].collidepoint(mouse_x, mouse_y):
            gestor_mano.cambiar_ordenacion('palo')
            resultado.update({
                'accion': 'ordenar_palo',
                'exito': True,
                'mensaje': 'Ordenado por Suit'
            })

        elif rects['descarte'].collidepoint(mouse_x, mouse_y) and tiene_cartas_seleccionadas and puede_descartar:
            res = gestor_partida.descartar_cartas(cartas_seleccionadas)
            if res['exito']:
                # *** EFECTO VISUAL PARA DESCARTE EXITOSO ***
                if efectos_visuales:
                    efectos_visuales.animar_panel_success("descartes", 30)

                resultado.update({
                    'accion': 'descarte',
                    'exito': True,
                    'mensaje': f"Descartadas {len(cartas_seleccionadas)} cartas",
                    'actualizar_mano': True
                })
            else:
                # *** EFECTO VISUAL PARA ERROR EN DESCARTE ***
                if efectos_visuales:
                    efectos_visuales.animar_panel_warning("descartes", 30)

                resultado.update({
                    'accion': 'descarte',
                    'exito': False,
                    'mensaje': res['error']
                })

        return resultado
