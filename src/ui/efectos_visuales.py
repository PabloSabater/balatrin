"""
Efectos visuales y animaciones estilo Balatro
"""
import pygame
import math
import random

class EfectosVisuales:
    """Sistema de efectos visuales para mejorar la experiencia de juego"""

    def __init__(self):
        self.particulas = []
        self.tiempo_efectos = {}
        self.animaciones_activas = {}

    def crear_efecto_score(self, x, y, puntos, color=(255, 215, 0)):
        """Crea un efecto de puntos flotantes cuando se gana score"""
        particula = {
            'x': x,
            'y': y,
            'vel_y': -2,
            'vel_x': random.uniform(-1, 1),
            'vida': 60,  # frames
            'vida_max': 60,
            'texto': f"+{puntos}",
            'color': color,
            'tamaño': 32
        }
        self.particulas.append(particula)

    def crear_efecto_mano_completada(self, x, y, tipo_mano):
        """Efecto cuando se completa una mano de poker"""
        # Crear múltiples partículas para el efecto
        for i in range(8):
            angulo = (i / 8) * 2 * math.pi
            vel_x = math.cos(angulo) * 3
            vel_y = math.sin(angulo) * 3

            particula = {
                'x': x,
                'y': y,
                'vel_x': vel_x,
                'vel_y': vel_y,
                'vida': 45,
                'vida_max': 45,
                'color': (255, 255, 100),
                'tamaño': 8
            }
            self.particulas.append(particula)

        # Texto principal del tipo de mano
        particula_texto = {
            'x': x,
            'y': y - 30,
            'vel_y': -1,
            'vel_x': 0,
            'vida': 90,
            'vida_max': 90,
            'texto': tipo_mano.replace('_', ' ').title(),
            'color': (255, 255, 255),
            'tamaño': 24
        }
        self.particulas.append(particula_texto)

    def crear_efecto_blind_completado(self, x, y):
        """Efecto especial cuando se completa un blind"""
        # Explosión de partículas doradas
        for i in range(20):
            angulo = random.uniform(0, 2 * math.pi)
            velocidad = random.uniform(2, 6)
            vel_x = math.cos(angulo) * velocidad
            vel_y = math.sin(angulo) * velocidad

            particula = {
                'x': x,
                'y': y,
                'vel_x': vel_x,
                'vel_y': vel_y,
                'vida': 80,
                'vida_max': 80,
                'color': (255, 215, 0),
                'tamaño': random.randint(4, 12)
            }
            self.particulas.append(particula)

    def animar_panel_warning(self, nombre_panel, duracion=30):
        """Anima un panel con efecto de advertencia (parpadeo rojo)"""
        self.animaciones_activas[nombre_panel] = {
            'tipo': 'warning',
            'tiempo_restante': duracion,
            'tiempo_total': duracion
        }

    def animar_panel_success(self, nombre_panel, duracion=60):
        """Anima un panel con efecto de éxito (destello verde/dorado)"""
        self.animaciones_activas[nombre_panel] = {
            'tipo': 'success',
            'tiempo_restante': duracion,
            'tiempo_total': duracion
        }

    def obtener_color_animacion(self, nombre_panel, color_base):
        """Devuelve el color modificado por animaciones activas"""
        if nombre_panel not in self.animaciones_activas:
            return color_base

        anim = self.animaciones_activas[nombre_panel]
        progreso = anim['tiempo_restante'] / anim['tiempo_total']

        if anim['tipo'] == 'warning':
            # Parpadeo rojo
            intensidad = (math.sin(progreso * 20) + 1) * 0.5
            return (
                min(255, color_base[0] + int(intensidad * 100)),
                max(0, color_base[1] - int(intensidad * 50)),
                max(0, color_base[2] - int(intensidad * 50))
            )
        elif anim['tipo'] == 'success':
            # Destello dorado
            intensidad = math.exp(-progreso * 3)  # Decay exponencial
            return (
                min(255, color_base[0] + int(intensidad * 100)),
                min(255, color_base[1] + int(intensidad * 100)),
                color_base[2]
            )

        return color_base

    def actualizar(self):
        """Actualiza todas las animaciones y efectos"""
        # Actualizar partículas
        particulas_activas = []
        for particula in self.particulas:
            particula['x'] += particula['vel_x']
            particula['y'] += particula['vel_y']
            particula['vida'] -= 1

            # Agregar gravedad a partículas sin texto
            if 'texto' not in particula:
                particula['vel_y'] += 0.1

            if particula['vida'] > 0:
                particulas_activas.append(particula)

        self.particulas = particulas_activas

        # Actualizar animaciones de paneles
        animaciones_activas = {}
        for nombre, anim in self.animaciones_activas.items():
            anim['tiempo_restante'] -= 1
            if anim['tiempo_restante'] > 0:
                animaciones_activas[nombre] = anim

        self.animaciones_activas = animaciones_activas

    def dibujar(self, screen):
        """Dibuja todos los efectos visuales"""
        for particula in self.particulas:
            alpha = particula['vida'] / particula['vida_max']

            if 'texto' in particula:
                # Partícula de texto
                font = pygame.font.Font(None, particula['tamaño'])
                color_con_alpha = (
                    int(particula['color'][0] * alpha),
                    int(particula['color'][1] * alpha),
                    int(particula['color'][2] * alpha)
                )
                texto_surface = font.render(particula['texto'], True, color_con_alpha)
                screen.blit(texto_surface, (particula['x'] - texto_surface.get_width()//2,
                                          particula['y'] - texto_surface.get_height()//2))
            else:
                # Partícula circular
                color_con_alpha = (
                    int(particula['color'][0] * alpha),
                    int(particula['color'][1] * alpha),
                    int(particula['color'][2] * alpha)
                )
                tamaño = int(particula['tamaño'] * alpha)
                if tamaño > 0:
                    pygame.draw.circle(screen, color_con_alpha,
                                     (int(particula['x']), int(particula['y'])), tamaño)


class AnimacionCartas:
    """Animaciones específicas para cartas"""

    @staticmethod
    def efecto_carta_seleccionada(screen, carta_rect, intensidad=0.5):
        """Efecto visual cuando una carta está seleccionada"""
        # Aura brillante alrededor de la carta con esquinas redondeadas
        expanded_rect = carta_rect.inflate(8, 8)
        alpha = int(255 * intensidad)

        # Crear surface temporal con alpha
        aura_surface = pygame.Surface((expanded_rect.width, expanded_rect.height), pygame.SRCALPHA)
        aura_surface.set_alpha(alpha)

        # Dibujar rectángulo con esquinas redondeadas
        pygame.draw.rect(aura_surface, (255, 215, 0), (0, 0, expanded_rect.width, expanded_rect.height), border_radius=15)

        screen.blit(aura_surface, expanded_rect.topleft)

    @staticmethod
    def efecto_carta_puntuable(screen, carta_rect, tiempo=0):
        """Efecto visual para cartas que contribuyen al score"""
        # Pulso sutil con esquinas redondeadas
        intensidad = (math.sin(tiempo * 0.1) + 1) * 0.3
        expanded_rect = carta_rect.inflate(4, 4)
        alpha = int(100 * intensidad)

        # Crear surface temporal con alpha
        pulso_surface = pygame.Surface((expanded_rect.width, expanded_rect.height), pygame.SRCALPHA)
        pulso_surface.set_alpha(alpha)

        # Dibujar rectángulo con esquinas redondeadas
        pygame.draw.rect(pulso_surface, (100, 255, 100), (0, 0, expanded_rect.width, expanded_rect.height), border_radius=12)

        screen.blit(pulso_surface, expanded_rect.topleft)

    @staticmethod
    def efecto_hover_carta(screen, carta_rect, mouse_pos):
        """Efecto cuando el mouse está sobre una carta"""
        if carta_rect.collidepoint(mouse_pos):
            # Borde brillante con esquinas redondeadas
            pygame.draw.rect(screen, (255, 255, 255), carta_rect, 3, border_radius=10)
            return True
        return False


class TransicionesUI:
    """Sistema de transiciones suaves para elementos de UI"""

    def __init__(self):
        self.transiciones = {}

    def agregar_transicion(self, nombre, valor_inicial, valor_final, duracion_frames):
        """Agrega una nueva transición"""
        self.transiciones[nombre] = {
            'inicio': valor_inicial,
            'fin': valor_final,
            'actual': valor_inicial,
            'duracion': duracion_frames,
            'tiempo': 0
        }

    def actualizar_transicion(self, nombre):
        """Actualiza una transición específica"""
        if nombre not in self.transiciones:
            return None

        trans = self.transiciones[nombre]
        trans['tiempo'] += 1

        # Interpolación suave (ease-out)
        progreso = min(1.0, trans['tiempo'] / trans['duracion'])
        progreso_suave = 1 - (1 - progreso) ** 3

        trans['actual'] = trans['inicio'] + (trans['fin'] - trans['inicio']) * progreso_suave

        # Eliminar transición completada
        if progreso >= 1.0:
            valor_final = trans['actual']
            del self.transiciones[nombre]
            return valor_final

        return trans['actual']

    def obtener_valor(self, nombre, valor_por_defecto=0):
        """Obtiene el valor actual de una transición"""
        if nombre in self.transiciones:
            return self.transiciones[nombre]['actual']
        return valor_por_defecto

    def esta_activa(self, nombre):
        """Verifica si una transición está activa"""
        return nombre in self.transiciones
