"""
Componentes de botones y controles de UI
"""
import pygame

class BotonRenderer:
    """Renderiza diferentes tipos de botones"""

    @staticmethod
    def dibujar_boton_grande(screen, texto, x, y, ancho, alto, activo=True, destacado=False, hover=False, color_personalizado=None):
        """Dibuja un botón grande estilo Balatro con efecto hover y color personalizado"""
        if color_personalizado:
            # Usar colores personalizados
            if hover and activo:
                if color_personalizado == "azul":
                    color_fondo = (80, 150, 200)
                    color_borde = (150, 200, 255)
                    color_brillo = (120, 180, 255)  # Brillo azul
                elif color_personalizado == "rojo":
                    color_fondo = (200, 80, 80)
                    color_borde = (255, 150, 150)
                    color_brillo = (255, 120, 120)  # Brillo rojo
                elif color_personalizado == "verde":
                    color_fondo = (80, 200, 80)
                    color_borde = (150, 255, 150)
                    color_brillo = (120, 255, 120)  # Brillo verde
                else:
                    # Color por defecto si no se reconoce
                    color_fondo = (80, 150, 200)
                    color_borde = (150, 200, 255)
                    color_brillo = (120, 180, 255)  # Brillo azul por defecto
                color_texto = (255, 255, 255)
                grosor_borde = 4
                # Efecto de brillo con color correspondiente
                pygame.draw.rect(screen, color_brillo, pygame.Rect(x-2, y-2, ancho+4, alto+4))
            elif destacado and activo:
                if color_personalizado == "azul":
                    color_fondo = (50, 120, 180)
                    color_borde = (100, 150, 255)
                elif color_personalizado == "rojo":
                    color_fondo = (180, 50, 50)
                    color_borde = (255, 100, 100)
                elif color_personalizado == "verde":
                    color_fondo = (50, 180, 50)
                    color_borde = (100, 255, 100)
                color_texto = (255, 255, 255)
                grosor_borde = 4
            elif activo:
                if color_personalizado == "azul":
                    color_fondo = (70, 130, 180) if not hover else (90, 150, 200)
                    color_borde = (100, 160, 210)
                elif color_personalizado == "rojo":
                    color_fondo = (150, 50, 50) if not hover else (180, 70, 70)  # Rojo normal
                    color_borde = (200, 100, 100)
                elif color_personalizado == "verde":
                    color_fondo = (50, 150, 50) if not hover else (70, 180, 70)  # Verde
                    color_borde = (100, 200, 100)
                else:
                    # Color por defecto si no se reconoce
                    color_fondo = (70, 130, 180) if not hover else (90, 150, 200)
                    color_borde = (100, 160, 210)
                color_texto = (255, 255, 255)
                grosor_borde = 2
            else:
                # Botones inactivos mantienen su color pero apagado
                if color_personalizado == "azul":
                    color_fondo = (40, 70, 100)   # Azul apagado
                    color_borde = (60, 90, 120)
                    color_texto = (150, 180, 200)  # Texto azul claro
                elif color_personalizado == "rojo":
                    color_fondo = (100, 40, 40)   # Rojo apagado
                    color_borde = (120, 60, 60)
                    color_texto = (200, 150, 150)  # Texto rojo claro
                elif color_personalizado == "verde":
                    color_fondo = (40, 100, 40)   # Verde apagado
                    color_borde = (60, 120, 60)
                    color_texto = (150, 200, 150)  # Texto verde claro
                else:
                    # Color por defecto inactivo
                    color_fondo = (60, 60, 60)
                    color_borde = (80, 80, 80)
                    color_texto = (120, 120, 120)
                grosor_borde = 1
        else:
            # Colores originales para compatibilidad
            if hover and activo:
                color_fondo = (80, 150, 200) if not destacado else (70, 220, 70)
                color_texto = (255, 255, 255)
                color_borde = (150, 200, 255)
                grosor_borde = 4
                pygame.draw.rect(screen, (200, 220, 255), pygame.Rect(x-2, y-2, ancho+4, alto+4))
            elif destacado and activo:
                color_fondo = (50, 200, 50)
                color_texto = (255, 255, 255)
                color_borde = (100, 255, 100)
                grosor_borde = 4
            elif activo:
                color_fondo = (70, 130, 180)
                color_texto = (255, 255, 255)
                color_borde = (100, 150, 200)
                grosor_borde = 2
            else:
                color_fondo = (60, 60, 60)
                color_texto = (120, 120, 120)
                color_borde = (80, 80, 80)
                grosor_borde = 1

        rect = pygame.Rect(x, y, ancho, alto)
        pygame.draw.rect(screen, color_fondo, rect)
        pygame.draw.rect(screen, color_borde, rect, grosor_borde)

        font = pygame.font.Font(None, 32)
        texto_surface = font.render(texto, True, color_texto)
        texto_rect = texto_surface.get_rect(center=rect.center)
        screen.blit(texto_surface, texto_rect)

        return rect

    @staticmethod
    def dibujar_boton_ordenacion(screen, texto, x, y, ancho, alto, activo=False, hover=False):
        """Dibuja botones de ordenación amarillos con efecto hover"""
        if hover:
            if activo:
                color_fondo = (220, 190, 80)  # Amarillo hover activo
                color_brillo = (255, 240, 150)  # Brillo amarillo
            else:
                color_fondo = (160, 130, 50)  # Amarillo hover inactivo
                color_brillo = (200, 170, 100)  # Brillo amarillo apagado
            color_texto = (255, 255, 255)
            color_borde = (255, 220, 120)
            # Efecto de brillo con color amarillo correspondiente
            pygame.draw.rect(screen, color_brillo, pygame.Rect(x-1, y-1, ancho+2, alto+2))
        elif activo:
            color_fondo = (255, 235, 140)  # Amarillo pastel MUY brillante para activo
            color_texto = (60, 40, 10)     # Texto muy oscuro para contraste
            color_borde = (255, 215, 0)    # Borde dorado para destacar
        else:
            color_fondo = (120, 100, 30)  # Amarillo apagado para no seleccionado
            color_texto = (200, 180, 120)  # Texto amarillo apagado
            color_borde = (160, 140, 70)

        rect = pygame.Rect(x, y, ancho, alto)
        pygame.draw.rect(screen, color_fondo, rect)
        pygame.draw.rect(screen, color_borde, rect, 2)

        font = pygame.font.Font(None, 24)
        texto_surface = font.render(texto, True, color_texto)
        texto_rect = texto_surface.get_rect(center=rect.center)
        screen.blit(texto_surface, texto_rect)

        return rect

    @staticmethod
    def dibujar_boton_play(screen, texto, x, y, ancho, alto, activo=False, hover=False, pulsado=False):
        """Dibuja el botón Play con estilo azul y efectos avanzados"""
        # Desplazamiento al pulsar
        offset_y = 3 if pulsado else 0
        y_efectivo = y + offset_y

        # Colores azul (más azul, menos verdoso)
        if activo and hover:
            color_fondo = (30, 100, 200)  # Azul oscuro hover
            color_brillo = (80, 150, 255)  # Brillo azul
            color_borde = (50, 120, 220)
            color_texto = (255, 255, 255)
        elif activo:
            color_fondo = (50, 130, 255)  # Azul base vibrante
            color_borde = (80, 160, 255)
            color_brillo = None  # No hay brillo en estado normal
            color_texto = (255, 255, 255)
        else:
            # Estado desactivado - gris oscuro con texto gris claro
            color_fondo = (60, 60, 60)  # Gris oscuro
            color_borde = (80, 80, 80)  # Gris ligeramente más claro para el borde
            color_brillo = None  # No hay brillo cuando está inactivo
            color_texto = (150, 150, 150)  # Texto gris claro

        # Efecto de brillo en hover (solo si existe y está activo)
        if activo and hover and color_brillo:
            # Rectángulo con bordes redondeados para el brillo
            brillo_surf = pygame.Surface((ancho+4, alto+4), pygame.SRCALPHA)
            pygame.draw.rect(brillo_surf, color_brillo, brillo_surf.get_rect(), border_radius=12)
            screen.blit(brillo_surf, (x-2, y_efectivo-2))

        # Botón principal con bordes redondeados
        boton_surf = pygame.Surface((ancho, alto), pygame.SRCALPHA)
        pygame.draw.rect(boton_surf, color_fondo, boton_surf.get_rect(), border_radius=10)
        pygame.draw.rect(boton_surf, color_borde, boton_surf.get_rect(), width=3, border_radius=10)
        screen.blit(boton_surf, (x, y_efectivo))

        # Texto con tamaño ajustado a botones grandes (reducido)
        font = pygame.font.Font(None, 36)  # Reducido de 48 a 36
        texto_surface = font.render(texto, True, color_texto)
        rect = pygame.Rect(x, y_efectivo, ancho, alto)
        texto_rect = texto_surface.get_rect(center=rect.center)
        screen.blit(texto_surface, texto_rect)

        return rect

    @staticmethod
    def dibujar_boton_descarte(screen, texto, x, y, ancho, alto, activo=False, hover=False, pulsado=False):
        """Dibuja el botón Descarte con estilo rojo y efectos avanzados"""
        # Desplazamiento al pulsar
        offset_y = 3 if pulsado else 0
        y_efectivo = y + offset_y

        # Colores rojos
        if activo and hover:
            color_fondo = (180, 0, 0)  # Rojo oscuro hover
            color_brillo = (220, 50, 50)  # Brillo rojo
            color_borde = (200, 30, 30)
            color_texto = (255, 255, 255)
        elif activo:
            color_fondo = (220, 50, 50)  # Rojo base
            color_borde = (255, 80, 80)
            color_brillo = None  # No hay brillo en estado normal
            color_texto = (255, 255, 255)
        else:
            # Estado desactivado - gris oscuro con texto gris claro
            color_fondo = (60, 60, 60)  # Gris oscuro
            color_borde = (80, 80, 80)  # Gris ligeramente más claro para el borde
            color_brillo = None  # No hay brillo cuando está inactivo
            color_texto = (150, 150, 150)  # Texto gris claro

        # Efecto de brillo en hover (solo si existe y está activo)
        if activo and hover and color_brillo:
            # Rectángulo con bordes redondeados para el brillo
            brillo_surf = pygame.Surface((ancho+4, alto+4), pygame.SRCALPHA)
            pygame.draw.rect(brillo_surf, color_brillo, brillo_surf.get_rect(), border_radius=12)
            screen.blit(brillo_surf, (x-2, y_efectivo-2))

        # Botón principal con bordes redondeados
        boton_surf = pygame.Surface((ancho, alto), pygame.SRCALPHA)
        pygame.draw.rect(boton_surf, color_fondo, boton_surf.get_rect(), border_radius=10)
        pygame.draw.rect(boton_surf, color_borde, boton_surf.get_rect(), width=3, border_radius=10)
        screen.blit(boton_surf, (x, y_efectivo))

        # Texto con tamaño ajustado a botones grandes (reducido)
        font = pygame.font.Font(None, 36)  # Reducido de 48 a 36
        texto_surface = font.render(texto, True, color_texto)
        rect = pygame.Rect(x, y_efectivo, ancho, alto)
        texto_rect = texto_surface.get_rect(center=rect.center)
        screen.blit(texto_surface, texto_rect)

        return rect

    @staticmethod
    def dibujar_boton_valor(screen, texto, x, y, ancho, alto, activo=False, hover=False):
        """Dibuja el botón Valor con estilo amarillo pastel"""
        # Colores amarillo pastel con mejor diferenciación para estado activo
        if hover:
            if activo:
                color_fondo = (200, 180, 80)  # Amarillo pastel oscuro hover activo
                color_brillo = (230, 210, 120)  # Brillo amarillo pastel
            else:
                color_fondo = (180, 160, 70)  # Amarillo pastel oscuro hover inactivo
                color_brillo = (210, 190, 100)  # Brillo amarillo pastel apagado
            color_borde = (220, 200, 100)
            color_texto = (255, 255, 255)  # Texto blanco en hover

            # Efecto de brillo con bordes redondeados
            brillo_surf = pygame.Surface((ancho+2, alto+2), pygame.SRCALPHA)
            pygame.draw.rect(brillo_surf, color_brillo, brillo_surf.get_rect(), border_radius=8)
            screen.blit(brillo_surf, (x-1, y-1))
        elif activo:
            color_fondo = (255, 235, 140)  # Amarillo pastel MUY brillante para activo
            color_borde = (255, 215, 0)    # Borde dorado para destacar
            color_texto = (60, 40, 10)     # Texto muy oscuro para contraste
        else:
            color_fondo = (180, 160, 100)  # Amarillo pastel apagado
            color_borde = (200, 180, 120)
            color_texto = (100, 80, 40)    # Texto oscuro para inactivo

        # Botón con bordes redondeados
        boton_surf = pygame.Surface((ancho, alto), pygame.SRCALPHA)
        pygame.draw.rect(boton_surf, color_fondo, boton_surf.get_rect(), border_radius=6)
        pygame.draw.rect(boton_surf, color_borde, boton_surf.get_rect(), width=2, border_radius=6)
        screen.blit(boton_surf, (x, y))

        font = pygame.font.Font(None, 32)
        texto_surface = font.render(texto, True, color_texto)
        rect = pygame.Rect(x, y, ancho, alto)
        texto_rect = texto_surface.get_rect(center=rect.center)
        screen.blit(texto_surface, texto_rect)
        return rect

    @staticmethod
    def dibujar_boton_palo(screen, texto, x, y, ancho, alto, activo=False, hover=False):
        """Dibuja el botón Palo con estilo amarillo pastel"""
        # Colores amarillo pastel con mejor diferenciación para estado activo
        if hover:
            if activo:
                color_fondo = (200, 180, 80)  # Amarillo pastel oscuro hover activo
                color_brillo = (230, 210, 120)  # Brillo amarillo pastel
            else:
                color_fondo = (180, 160, 70)  # Amarillo pastel oscuro hover inactivo
                color_brillo = (210, 190, 100)  # Brillo amarillo pastel apagado
            color_borde = (220, 200, 100)
            color_texto = (255, 255, 255)  # Texto blanco en hover

            # Efecto de brillo con bordes redondeados
            brillo_surf = pygame.Surface((ancho+2, alto+2), pygame.SRCALPHA)
            pygame.draw.rect(brillo_surf, color_brillo, brillo_surf.get_rect(), border_radius=8)
            screen.blit(brillo_surf, (x-1, y-1))
        elif activo:
            color_fondo = (255, 235, 140)  # Amarillo pastel MUY brillante para activo
            color_borde = (255, 215, 0)    # Borde dorado para destacar
            color_texto = (60, 40, 10)     # Texto muy oscuro para contraste
        else:
            color_fondo = (180, 160, 100)  # Amarillo pastel apagado
            color_borde = (200, 180, 120)
            color_texto = (100, 80, 40)    # Texto oscuro para inactivo

        # Botón con bordes redondeados
        boton_surf = pygame.Surface((ancho, alto), pygame.SRCALPHA)
        pygame.draw.rect(boton_surf, color_fondo, boton_surf.get_rect(), border_radius=6)
        pygame.draw.rect(boton_surf, color_borde, boton_surf.get_rect(), width=2, border_radius=6)
        screen.blit(boton_surf, (x, y))

        font = pygame.font.Font(None, 32)
        texto_surface = font.render(texto, True, color_texto)
        rect = pygame.Rect(x, y, ancho, alto)
        texto_rect = texto_surface.get_rect(center=rect.center)
        screen.blit(texto_surface, texto_rect)
        return rect
