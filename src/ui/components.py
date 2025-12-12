"""
Componentes de UI para renderizado de elementos individuales
"""
import pygame
import os

class PaloRenderer:
    """Renderiza símbolos de palos de cartas"""
    
    _simbolos_palos = None
    
    @classmethod
    def cargar_simbolos_palos(cls):
        """Carga los símbolos de palos desde archivos PNG"""
        if cls._simbolos_palos is not None:
            return cls._simbolos_palos
            
        simbolos = {}
        ruta_assets = os.path.join(os.path.dirname(__file__), '..', '..', 'assets', 'suits')

        archivos_palos = {
            'spades': 'spades.png',
            'hearts': 'hearts.png',
            'diamonds': 'diamonds.png',
            'clubs': 'clubs.png'
        }

        for palo, archivo in archivos_palos.items():
            ruta_completa = os.path.join(ruta_assets, archivo)
            try:
                if os.path.exists(ruta_completa):
                    imagen = pygame.image.load(ruta_completa)
                    simbolos[palo] = imagen
                else:
                    simbolos[palo] = None
            except:
                simbolos[palo] = None

        cls._simbolos_palos = simbolos
        return simbolos

    @classmethod
    def dibujar_emoji_palo(cls, screen, carta, x, y, size=20):
        """Dibuja el símbolo del palo de la carta usando PNG o fallback a texto"""
        simbolos = cls.cargar_simbolos_palos()
        color = carta.get_color()
        simbolo_imagen = simbolos.get(carta.palo)

        if simbolo_imagen is not None:
            # Redimensionar la imagen al tamaño deseado
            imagen_escalada = pygame.transform.scale(simbolo_imagen, (size, size))

            # Si la carta es roja (hearts/diamonds), colorear la imagen
            if carta.palo in ['hearts', 'diamonds']:
                # Crear una superficie con el color rojo
                superficie_coloreada = imagen_escalada.copy()
                superficie_coloreada.fill(color, special_flags=pygame.BLEND_MULT)
                screen.blit(superficie_coloreada, (x, y))
            else:
                # Para spades y clubs (negro), usar la imagen directamente
                screen.blit(imagen_escalada, (x, y))
        else:
            # Fallback a texto si no hay imagen
            simbolos_unicode = {
                'spades': '♠',
                'hearts': '♥',
                'diamonds': '♦',
                'clubs': '♣'
            }

            simbolo = simbolos_unicode.get(carta.palo, carta.palo[0].upper())

            # Intentar con fuentes del sistema que soporten Unicode
            fuentes_a_probar = [
                'Arial Unicode MS',
                'Lucida Grande',
                'DejaVu Sans',
                'Arial',
                'Helvetica',
                None
            ]

            texto_renderizado = None
            for nombre_fuente in fuentes_a_probar:
                try:
                    if nombre_fuente:
                        font = pygame.font.SysFont(nombre_fuente, size)
                    else:
                        font = pygame.font.Font(None, size)

                    test_surface = font.render(simbolo, True, color)
                    if test_surface.get_width() > 0 and test_surface.get_height() > 0:
                        texto_renderizado = test_surface
                        break
                except:
                    continue

            # Si todo falla, usar letras como último recurso
            if texto_renderizado is None:
                try:
                    font = pygame.font.Font(None, size)
                    letra_palo = {'spades': 'S', 'hearts': 'H', 'diamonds': 'D', 'clubs': 'C'}
                    simbolo_fallback = letra_palo.get(carta.palo, carta.palo[0].upper())
                    texto_renderizado = font.render(simbolo_fallback, True, color)
                except:
                    font = pygame.font.Font(None, size)
                    texto_renderizado = font.render('?', True, color)

            if texto_renderizado:
                screen.blit(texto_renderizado, (x, y))

class CartaRenderer:
    """Renderiza cartas individuales"""

    @staticmethod
    def dibujar_carta(screen, carta, x, y, ancho=80, alto=120, seleccionada=False):
        """Dibuja una carta con efecto de selección estilo Balatro"""
        offset_y = -20 if seleccionada else 0

        # Borde dorado brillante si está seleccionada
        border_radius = 16  # Bordes redondeados para las cartas
        if seleccionada:
            color_borde = (255, 215, 0)
            grosor_borde = 4
            # Efecto de brillo adicional
            pygame.draw.rect(screen, (255, 255, 100),
                            pygame.Rect(x-2, y + offset_y-2, ancho+4, alto+4), border_radius=border_radius+2)
        else:
            color_borde = (0, 0, 0)
            grosor_borde = 2

        rect = pygame.Rect(x, y + offset_y, ancho, alto)
        pygame.draw.rect(screen, (255, 255, 255), rect, border_radius=border_radius)
        pygame.draw.rect(screen, color_borde, rect, grosor_borde, border_radius=border_radius)

        font = pygame.font.Font(None, 36)
        color_palo = carta.get_color()

        # Dibujar valor
        valor_text = font.render(carta.valor, True, color_palo)
        screen.blit(valor_text, (x + 5, y + offset_y + 5))

        # Dibujar emoji del palo
        PaloRenderer.dibujar_emoji_palo(screen, carta, x + 5, y + offset_y + 40, 24)

        # Versión pequeña rotada
        small_font = pygame.font.Font(None, 24)
        small_valor = small_font.render(carta.valor, True, color_palo)
        small_valor_rotated = pygame.transform.rotate(small_valor, 180)
        screen.blit(small_valor_rotated, (x + ancho - 25, y + offset_y + alto - 30))
        PaloRenderer.dibujar_emoji_palo(screen, carta, x + ancho - 25, y + offset_y + alto - 55, 16)

    @staticmethod
    def dibujar_chips_carta(screen, carta, x, y):
        """Dibuja los chips/puntaje de la carta cuando está seleccionada"""
        if hasattr(carta, 'puntaje') and carta.puntaje > 0:
            # Fondo del chip
            chip_rect = pygame.Rect(x - 20, y, 40, 20)
            pygame.draw.rect(screen, (50, 150, 50), chip_rect, border_radius=10)
            pygame.draw.rect(screen, (100, 200, 100), chip_rect, 2, border_radius=10)

            # Texto del chip
            font = pygame.font.Font(None, 16)
            chip_text = font.render(str(carta.puntaje), True, (255, 255, 255))
            text_rect = chip_text.get_rect(center=chip_rect.center)
            screen.blit(chip_text, text_rect)

class AreaRenderer:
    """Renderiza áreas y fondos de la interfaz"""

    @staticmethod
    def dibujar_area_mano(screen, area_x, area_y, area_ancho, area_alto):
        """Dibuja el área de fondo para las cartas de la mano"""
        border_radius_area = 24
        rect_mano = pygame.Surface((area_ancho, area_alto), pygame.SRCALPHA)
        rect_mano = rect_mano.convert_alpha()
        rect_mano.fill((0, 0, 0, 0))
        # Reducir opacidad de 191 a 80 para mejor visibilidad del fondo verde
        pygame.draw.rect(rect_mano, (20, 20, 20, 80), rect_mano.get_rect(), border_radius=border_radius_area)
        screen.blit(rect_mano, (area_x, area_y))

    @staticmethod
    def dibujar_panel_informacion(screen, x, y, ancho, alto, titulo, color_borde=(100, 150, 100)):
        """Dibuja un panel de información básico"""
        # Fondo del panel
        pygame.draw.rect(screen, (25, 45, 35), pygame.Rect(x, y, ancho, alto))
        pygame.draw.rect(screen, color_borde, pygame.Rect(x, y, ancho, alto), 2)

        # Título del panel
        font_titulo = pygame.font.Font(None, 24)
        titulo_surface = font_titulo.render(titulo, True, (200, 200, 200))
        titulo_rect = titulo_surface.get_rect()
        titulo_rect.x = x + 10
        titulo_rect.y = y + 5
        screen.blit(titulo_surface, titulo_rect)
