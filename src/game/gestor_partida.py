"""
a de gestión de partidas para Balatro
Maneja score, manos restantes, descartes y historial de jugadas
"""
from .sistema_blinds import GestorBlinds
from .gestor_baraja import GestorBaraja
from ..core.poker_engine import ManoPoker

class HistorialJugada:
    """Representa una jugada individual en el historial"""
    def __init__(self, cartas_jugadas, tipo_mano, chips_base, chips_cartas, multiplicador, puntuacion_total):
        self.cartas_jugadas = cartas_jugadas[:]  # Copia de las cartas jugadas
        self.tipo_mano = tipo_mano
        self.chips_base = chips_base
        self.chips_cartas = chips_cartas
        self.multiplicador = multiplicador
        self.puntuacion_total = puntuacion_total

    def __str__(self):
        cartas_str = ", ".join([f"{c.valor}{c.get_emoji()}" for c in self.cartas_jugadas])
        return f"{self.tipo_mano.replace('_', ' ').title()}: {cartas_str} = {self.puntuacion_total} pts"

class GestorPartida:
    """Gestiona el estado de una partida completa"""

    def __init__(self, manos_iniciales=3, descartes_por_mano=3, usar_blinds=True, tamano_mano=8, palos=None):
        self.score_total = 0
        self.manos_restantes = manos_iniciales
        self.manos_iniciales = manos_iniciales
        self.descartes_por_mano = descartes_por_mano
        self.descartes_restantes = descartes_por_mano  # Agregar contador de descartes restantes
        self.historial_jugadas = []
        self.mano_actual = 1

        # Sistema de blinds
        self.usar_blinds = usar_blinds
        if usar_blinds:
            self.gestor_blinds = GestorBlinds()
            self.objetivo_score = self.gestor_blinds.blind_actual.objetivo_score
        else:
            self.gestor_blinds = None
            self.objetivo_score = 300  # Objetivo por defecto si no se usan blinds

        # Sistema de baraja persistente
        self.gestor_baraja = GestorBaraja(tamano_mano, palos)

    def calcular_score_jugada(self, mano_poker, cartas_jugadas_orden):
        """
        Calcula el score de una jugada según el sistema de Balatro
        cartas_jugadas_orden: lista de cartas en el orden que fueron jugadas (izquierda a derecha)
        """
        if not mano_poker or not mano_poker.tipo_mano:
            return None

        # 1. Chips base de la mano
        chips_base = mano_poker.obtener_chips_mano()

        # 2. Chips de las cartas puntuables
        chips_cartas = 0
        for carta in cartas_jugadas_orden:
            if carta.esPuntuable:
                chips_cartas += carta.puntaje

        # 3. Multiplicador base de la mano
        multiplicador = mano_poker.obtener_multiplicador_mano()

        # 4. Calcular puntuación final
        chips_totales = chips_base + chips_cartas
        puntuacion_total = chips_totales * multiplicador

        return {
            'chips_base': chips_base,
            'chips_base_mano': chips_base,  # Alias para compatibilidad
            'chips_cartas': chips_cartas,
            'chips_totales': chips_totales,
            'multiplicador': multiplicador,
            'multiplicador_total': multiplicador,  # Alias para compatibilidad
            'puntuacion_total': puntuacion_total,
            'tipo_mano': mano_poker.tipo_mano
        }

    def jugar_mano(self, cartas_seleccionadas):
        """
        Ejecuta una jugada con las cartas seleccionadas
        Retorna el resultado de la jugada o None si no es válida
        """
        if self.manos_restantes <= 0:
            return None
        # Obtener cartas de la mano actual
        cartas_mano = self.gestor_baraja.obtener_cartas_mano()

        if len(cartas_seleccionadas) == 0 or len(cartas_seleccionadas) > 5:
            return None

        # Evaluar la mano de poker
        mano_poker = ManoPoker(cartas_seleccionadas)
        # Calcular puntuación
        resultado = self.calcular_score_jugada(mano_poker, cartas_seleccionadas)
        if not resultado:
            return None

        # Actualizar estado del juego
        self.score_total += resultado['puntuacion_total']
        self.manos_restantes -= 1

        # Verificar si se alcanzó el objetivo de la ciega
        objetivo_alcanzado = self.verificar_objetivo_cumplido()

        # Remover cartas jugadas de la mano
        self.gestor_baraja.jugar_cartas(cartas_seleccionadas)

        # Completar la mano robando nuevas cartas (solo si no se alcanzó el objetivo)
        if not objetivo_alcanzado:
            self.gestor_baraja.completar_mano()

        # Agregar al historial
        jugada = HistorialJugada(
            cartas_seleccionadas,
            mano_poker.tipo_mano,
            resultado['chips_base'],
            resultado['chips_cartas'],
            resultado['multiplicador'],
            resultado['puntuacion_total']
        )
        self.historial_jugadas.append(jugada)
        resultado.update({
            'exito': True,
            'objetivo_alcanzado': objetivo_alcanzado
        })
        return resultado

    def descartar_cartas(self, cartas_seleccionadas):
        """Descarta las cartas seleccionadas y roba nuevas"""
        if self.descartes_restantes <= 0:
            return {'exito': False, 'error': 'No quedan descartes disponibles'}

        cartas_mano = self.gestor_baraja.obtener_cartas_mano()

        # Descartar cartas seleccionadas
        cartas_descartadas = self.gestor_baraja.descartar_cartas(cartas_seleccionadas)

        if len(cartas_descartadas) > 0:
            # Decrementar descartes restantes
            self.descartes_restantes -= 1

            # Completar la mano robando nuevas cartas
            cartas_robadas = self.gestor_baraja.completar_mano()
            return {'exito': True, 'cartas_descartadas': len(cartas_descartadas)}
        else:
            return {'exito': False, 'error': 'No se pudieron descartar las cartas'}

    def puede_descartar(self):
        """Verifica si se pueden descartar cartas"""
        return self.descartes_restantes > 0

    def verificar_objetivo_cumplido(self):
        """Verifica si se ha cumplido el objetivo del blind actual"""
        return self.score_total >= self.objetivo_score

    def siguiente_blind(self):
        """Avanza al siguiente blind y resetea el estado para la nueva ronda"""
        if self.usar_blinds and self.gestor_blinds:
            # Completar blind actual si se cumplió el objetivo
            if self.verificar_objetivo_cumplido():
                self.gestor_blinds.completar_blind_actual()

            # Avanzar al siguiente blind
            self.gestor_blinds.siguiente_blind()
            self.objetivo_score = self.gestor_blinds.blind_actual.objetivo_score

        # Resetear estado para la nueva ronda
        self.score_total = 0
        self.manos_restantes = self.manos_iniciales
        self.descartes_restantes = self.descartes_por_mano  # Resetear descartes también
        self.historial_jugadas.clear()
        self.mano_actual = 1

        # Generar nueva baraja/mano
        self.gestor_baraja = GestorBaraja(self.gestor_baraja.tamano_mano, self.gestor_baraja.palos)

    def obtener_estado_partida(self):
        """Retorna el estado completo de la partida"""
        estado = {
            'score_total': self.score_total,
            'objetivo_score': self.objetivo_score,
            'manos_restantes': self.manos_restantes,
            'objetivo_cumplido': self.verificar_objetivo_cumplido(),
            'cartas_mano': self.gestor_baraja.obtener_cartas_mano(),
            'estadisticas_baraja': self.gestor_baraja.obtener_estadisticas(),
            'historial_jugadas': self.historial_jugadas[-5:]  # Últimas 5 jugadas
        }

        if self.usar_blinds and self.gestor_blinds:
            estado['blind_info'] = self.gestor_blinds.obtener_info_progreso()

        return estado

    def reiniciar_partida(self):
        """Reinicia completamente la partida"""
        self.score_total = 0
        self.manos_restantes = self.manos_iniciales
        self.historial_jugadas.clear()
        self.mano_actual = 1

        if self.usar_blinds and self.gestor_blinds:
            self.gestor_blinds.resetear_progreso()
            self.objetivo_score = self.gestor_blinds.blind_actual.objetivo_score

        # Reinicializar baraja
        self.gestor_baraja = GestorBaraja(self.gestor_baraja.tamano_mano, self.gestor_baraja.palos)

    def obtener_mano_actual(self):
        """Retorna las cartas actuales en la mano"""
        return self.gestor_baraja.obtener_cartas_mano()

    def obtener_mazo_restante(self):
        """Retorna el número de cartas restantes en el mazo"""
        return len(self.gestor_baraja.mazo_disponible)

    def get_estadisticas_baraja(self):
        """Retorna estadísticas de la baraja"""
        return self.gestor_baraja.obtener_estadisticas()


    def partida_terminada(self):
        """Verifica si la partida ha terminado"""
        # La partida termina solo si se agotaron las manos SIN alcanzar el objetivo
        return self.manos_restantes <= 0 and not self.verificar_objetivo_cumplido()

    def partida_ganada(self):
        """Verifica si se ganó la partida (objetivo cumplido)"""
        return self.verificar_objetivo_cumplido()

    def get_info_partida(self):
        """Retorna información de la partida en el formato esperado por la UI"""
        # Obtener estado base
        estado_base = self.obtener_estado_partida()

        # Crear diccionario con formato esperado por la UI
        info = {
            'score_total': estado_base['score_total'],
            'objetivo_score': estado_base['objetivo_score'],
            'manos_restantes': estado_base['manos_restantes'],
            'descartes_restantes': self.descartes_restantes,  # Usar el atributo correcto
            'objetivo_cumplido': estado_base['objetivo_cumplido'],
            'cartas_mano': estado_base['cartas_mano'],
            'estadisticas_baraja': estado_base['estadisticas_baraja'],
            'historial_jugadas': estado_base['historial_jugadas']
        }

        # Agregar información de blinds si está disponible
        if self.usar_blinds and self.gestor_blinds:
            blind_info = self.gestor_blinds.obtener_info_progreso()
            info.update({
                'ante': blind_info.get('ante', 1),
                'blind_nombre': blind_info.get('tipo_blind', 'Small Blind'),
                'progreso_ante': f"{self.gestor_blinds.indice_blind + 1}/3",
                'dinero_total': blind_info.get('dinero_total', 0)
            })
        else:
            # Valores por defecto si no se usan blinds
            info.update({
                'ante': 1,
                'blind_nombre': 'Sin Blinds',
                'progreso_ante': '1/1',
                'dinero_total': 0
            })

        return info

    def completar_blind_actual(self):
        """Completa el blind actual y avanza al siguiente"""
        if self.usar_blinds and self.gestor_blinds and self.verificar_objetivo_cumplido():
            exito = self.gestor_blinds.completar_blind_actual()
            if exito:
                self.siguiente_blind()
                return True
        return False

    def get_info_blind_actual(self):
        """Retorna información del blind actual"""
        if self.usar_blinds and self.gestor_blinds:
            info = self.gestor_blinds.obtener_info_progreso()
            return {
                'nombre': info['tipo_blind'],
                'ante': info['ante'],
                'progreso_ante': f"{self.gestor_blinds.indice_blind + 1}/3",
                'dinero_total': info['dinero_total']
            }
        return None