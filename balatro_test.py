import pygame
import sys
import random
from old.carta_old import Carta
from old.poker_engine_old import ManoPoker

def crear_mano_aleatoria(num_cartas=8):
    """Crea una mano aleatoria de cartas"""
    mazo = Carta.crear_mazo_completo()
    random.shuffle(mazo)
    return mazo[:num_cartas]

def dibujar_emoji_palo(screen, carta, x, y, size=20):
    """Dibuja el emoji del palo de la carta con fallback a símbolos ASCII"""
    simbolos_ascii = {
        'spades': '♠',
        'hearts': '♥',
        'diamonds': '♦',
        'clubs': '♣'
    }

    color = carta.get_color()
    emoji = carta.get_emoji()
    fuentes_emoji = [
        ('Apple Color Emoji', size),
        ('Segoe UI Emoji', size),
        ('Noto Color Emoji', size),
        ('AppleColorEmoji', size)
    ]

    texto_renderizado = None

    for nombre_fuente, font_size in fuentes_emoji:
        try:
            font = pygame.font.SysFont(nombre_fuente, font_size)
            test_surface = font.render(emoji, True, color)
            if test_surface.get_width() > 0:
                texto_renderizado = test_surface
                break
        except:
            continue

    if texto_renderizado is None:
        try:
            font = pygame.font.Font(None, size)
            simbolo = simbolos_ascii.get(carta.palo, carta.palo[0].upper())
            texto_renderizado = font.render(simbolo, True, color)
        except:
            font = pygame.font.Font(None, size)
            texto_renderizado = font.render(carta.palo[0].upper(), True, color)

    if texto_renderizado:
        screen.blit(texto_renderizado, (x, y))

def dibujar_carta(screen, carta, x, y, ancho=80, alto=120, seleccionada=False):
    """Dibuja una carta, resaltada si está seleccionada"""
    # Efecto de selección: mover hacia arriba y cambiar borde
    offset_y = -10 if seleccionada else 0
    color_borde = (255, 215, 0) if seleccionada else (0, 0, 0)  # Dorado si seleccionada
    grosor_borde = 3 if seleccionada else 2

    rect = pygame.Rect(x, y + offset_y, ancho, alto)
    pygame.draw.rect(screen, (255, 255, 255), rect)
    pygame.draw.rect(screen, color_borde, rect, grosor_borde)

    font = pygame.font.Font(None, 36)
    color_palo = carta.get_color()

    # Dibujar valor
    valor_text = font.render(carta.valor, True, color_palo)
    screen.blit(valor_text, (x + 5, y + offset_y + 5))

    # Dibujar emoji del palo
    dibujar_emoji_palo(screen, carta, x + 5, y + offset_y + 40, 24)

    # Versión pequeña rotada en esquina inferior derecha
    small_font = pygame.font.Font(None, 24)
    small_valor = small_font.render(carta.valor, True, color_palo)
    small_valor_rotated = pygame.transform.rotate(small_valor, 180)
    screen.blit(small_valor_rotated, (x + ancho - 25, y + offset_y + alto - 30))
    dibujar_emoji_palo(screen, carta, x + ancho - 25, y + offset_y + alto - 55, 16)

def dibujar_info_mano(screen, mano_poker, x, y):
    """Dibuja información sobre la mano de poker actual"""
    if not mano_poker or not mano_poker.tipo_mano:
        return

    font_grande = pygame.font.Font(None, 48)
    font_mediano = pygame.font.Font(None, 36)
    font_pequeno = pygame.font.Font(None, 24)

    # Nombre de la mano
    nombre_mano = mano_poker.tipo_mano.replace('_', ' ').title()
    color_mano = (255, 255, 255)

    # Colores especiales para manos buenas
    if mano_poker.puntuacion_ranking >= 8:  # Poker o mejor
        color_mano = (255, 215, 0)  # Dorado
    elif mano_poker.puntuacion_ranking >= 6:  # Color o mejor
        color_mano = (192, 192, 192)  # Plateado
    elif mano_poker.puntuacion_ranking >= 4:  # Trio o mejor
        color_mano = (205, 127, 50)  # Bronce

    texto_mano = font_grande.render(nombre_mano, True, color_mano)
    screen.blit(texto_mano, (x, y))

    # Puntuación
    puntuacion = mano_poker.calcular_puntuacion()
    texto_puntos = font_mediano.render(f"{puntuacion['total']} puntos", True, (255, 255, 255))
    screen.blit(texto_puntos, (x, y + 50))

    # Desglose
    texto_desglose = font_pequeno.render(
        f"({puntuacion['chips']} chips × {puntuacion['mult']} mult)",
        True, (200, 200, 200)
    )
    screen.blit(texto_desglose, (x, y + 80))

def main():
    pygame.init()
    screen = pygame.display.set_mode((1000, 700))
    pygame.display.set_caption('Balatro - Test Manos')
    clock = pygame.time.Clock()
    verde_tapete = (31, 93, 58)

    # Configuración inicial
    mano_cartas = crear_mano_aleatoria(8)
    cartas_seleccionadas = []
    mano_actual = None

    # Fuentes
    font_titulo = pygame.font.Font(None, 48)
    font_instrucciones = pygame.font.Font(None, 24)

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    # Nueva mano
                    mano_cartas = crear_mano_aleatoria(8)
                    cartas_seleccionadas = []
                    mano_actual = None
                elif event.key == pygame.K_c:
                    # Limpiar selección
                    cartas_seleccionadas = []
                    mano_actual = None

            if event.type == pygame.MOUSEBUTTONDOWN:
                mouse_x, mouse_y = event.pos

                # Verificar clic en cartas
                for i, carta in enumerate(mano_cartas):
                    carta_x = 50 + i * 100
                    carta_y = 400
                    carta_rect = pygame.Rect(carta_x, carta_y - 10, 80, 130)  # -10 para cuenta selección

                    if carta_rect.collidepoint(mouse_x, mouse_y):
                        # Toggle selección
                        if carta in cartas_seleccionadas:
                            cartas_seleccionadas.remove(carta)
                        else:
                            if len(cartas_seleccionadas) < 5:  # Máximo 5 cartas
                                cartas_seleccionadas.append(carta)

                        # Evaluar mano si hay cartas seleccionadas
                        if cartas_seleccionadas:
                            mano_actual = ManoPoker(cartas_seleccionadas)
                        else:
                            mano_actual = None
                        break

        # Dibujar todo
        screen.fill(verde_tapete)

        # Título
        titulo = font_titulo.render('Balatro - Selecciona hasta 5 cartas', True, (255, 255, 255))
        screen.blit(titulo, (50, 50))

        # Instrucciones
        instrucciones = [
            "Haz clic en las cartas para seleccionarlas (máximo 5)",
            "ESPACIO: Nueva mano aleatoria",
            "C: Limpiar selección"
        ]

        for i, instruccion in enumerate(instrucciones):
            texto = font_instrucciones.render(instruccion, True, (200, 200, 200))
            screen.blit(texto, (50, 100 + i * 25))

        # Dibujar cartas de la mano
        for i, carta in enumerate(mano_cartas):
            carta_x = 50 + i * 100
            carta_y = 400
            seleccionada = carta in cartas_seleccionadas
            dibujar_carta(screen, carta, carta_x, carta_y, seleccionada=seleccionada)

        # Dibujar información de la mano actual
        if mano_actual:
            dibujar_info_mano(screen, mano_actual, 50, 200)

            # Mostrar cartas que forman la mano
            if mano_actual.cartas_importantes:
                texto_importantes = font_instrucciones.render(
                    "Cartas importantes de la mano:", True, (255, 255, 255)
                )
                screen.blit(texto_importantes, (400, 200))

                for i, carta in enumerate(mano_actual.cartas_importantes):
                    carta_x = 400 + i * 60
                    carta_y = 230
                    dibujar_carta(screen, carta, carta_x, carta_y, 60, 90)

        # Contador de cartas seleccionadas
        contador_text = font_instrucciones.render(
            f"Cartas seleccionadas: {len(cartas_seleccionadas)}/5",
            True, (255, 255, 255)
        )
        screen.blit(contador_text, (50, 580))

        pygame.display.flip()
        clock.tick(60)

if __name__ == '__main__':
    main()
