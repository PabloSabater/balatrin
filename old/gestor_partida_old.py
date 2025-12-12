"""
Sistema de gestión de partidas para Balatro
Maneja score, manos restantes, descartes y historial de jugadas
"""
from sistema_blinds_old import GestorBlinds
from gestor_baraja_old import GestorBaraja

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

        # Nuevo: Sistema de baraja persistente
        self.gestor_baraja = GestorBaraja(tamano_mano, palos)

    def calcular_score_jugada(self, mano_poker, cartas_jugadas_orden):
        """
        Calcula el score de una jugada según el sistema de Balatro
        cartas_jugadas_orden: lista de cartas en el orden que fueron jugadas (izquierda a derecha)
        """
        if not mano_poker or not mano_poker.tipo_mano:
            return None

        # Obtener valores base de la mano
        valores_base = mano_poker.VALORES_MANOS.get(mano_poker.tipo_mano, {'chips': 0, 'mult': 1})
        chips_base_mano = valores_base['chips']
        multiplicador_base = valores_base['mult']

        # Calcular chips de cartas individuales (de izquierda a derecha)
        chips_cartas = 0
        multiplicador_cartas = 1  # Para futuros modificadores

        for carta in cartas_jugadas_orden:
            # Chips base de la carta
            chips_cartas += carta.puntaje

            # Aquí se podrían agregar modificadores de cartas especiales en el futuro
            # if carta.tiene_modificador('multiplicador'):
            #     multiplicador_cartas *= carta.get_multiplicador()

        # Cálculo final
        chips_totales = chips_base_mano + chips_cartas
        multiplicador_total = multiplicador_base * multiplicador_cartas
        puntuacion_total = chips_totales * multiplicador_total

        return {
            'chips_base_mano': chips_base_mano,
            'chips_cartas': chips_cartas,
            'chips_totales': chips_totales,
            'multiplicador_base': multiplicador_base,
            'multiplicador_cartas': multiplicador_cartas,
            'multiplicador_total': multiplicador_total,
            'puntuacion_total': puntuacion_total
        }

    def registrar_jugada(self, mano_poker, cartas_jugadas_orden):
        """Registra una jugada y actualiza el score"""
        resultado = self.calcular_score_jugada(mano_poker, cartas_jugadas_orden)

        if resultado:
            # Crear entrada en el historial
            jugada = HistorialJugada(
                cartas_jugadas_orden,
                mano_poker.tipo_mano,
                resultado['chips_base_mano'],
                resultado['chips_cartas'],
                resultado['multiplicador_total'],
                resultado['puntuacion_total']
            )

            self.historial_jugadas.append(jugada)
            self.score_total += resultado['puntuacion_total']
            self.manos_restantes -= 1

            return resultado

        return None

    def nueva_mano(self):
        """Inicia una nueva mano (resetea descartes)"""
        self.mano_actual += 1
        return self.manos_restantes > 0

    def partida_terminada(self):
        """Verifica si la partida ha terminado (sin manos o objetivo alcanzado)"""
        return self.manos_restantes <= 0 or self.partida_ganada()

    def partida_ganada(self):
        """Verifica si se ha alcanzado el objetivo (si existe)"""
        if self.objetivo_score:
            return self.score_total >= self.objetivo_score
        return False

    def completar_blind_actual(self):
        """Completa el blind actual y avanza al siguiente"""
        if self.usar_blinds and self.gestor_blinds and self.partida_ganada():
            self.gestor_blinds.completar_blind_actual()
            # Actualizar objetivo para el nuevo blind
            self.objetivo_score = self.gestor_blinds.blind_actual.objetivo_score
            # Reiniciar para el nuevo blind PERO mantener estado de baraja
            self.score_total = 0
            self.manos_restantes = self.manos_iniciales
            self.historial_jugadas = []
            self.mano_actual = 1
            # NUEVO: Preparar nueva mano para el siguiente blind manteniendo cartas modificadas
            self.gestor_baraja.nueva_mano_para_blind()
            return True
        return False

    def procesar_cartas_jugadas(self, cartas_jugadas):
        """Procesa las cartas jugadas usando el gestor de baraja persistente"""
        return self.gestor_baraja.jugar_cartas(cartas_jugadas)

    def procesar_cartas_descartadas(self, cartas_descartadas):
        """Procesa las cartas descartadas usando el gestor de baraja persistente"""
        return self.gestor_baraja.descartar_cartas(cartas_descartadas)

    def obtener_mano_actual(self):
        """Obtiene la mano actual del gestor de baraja"""
        return self.gestor_baraja.obtener_mano_actual()

    def obtener_mazo_restante(self):
        """Obtiene las cartas restantes en el mazo"""
        return self.gestor_baraja.obtener_cartas_mazo_restante()

    def get_estadisticas_baraja(self):
        """Obtiene estadísticas detalladas de la baraja"""
        return self.gestor_baraja.obtener_estadisticas_baraja()

    def get_info_detallada_baraja(self):
        """Obtiene información detallada de la baraja para interfaz avanzada"""
        return self.gestor_baraja.obtener_info_detallada()

    def get_info_partida(self):
        """Obtiene información resumida de la partida"""
        return {
            'score_total': self.score_total,
            'manos_restantes': self.manos_restantes,
            'mano_actual': self.mano_actual,
            'total_jugadas': len(self.historial_jugadas),
            'objetivo_score': self.objetivo_score,
            'terminada': self.partida_terminada(),
            'ganada': self.partida_ganada()
        }

    def get_historial_reciente(self, ultimas=5):
        """Obtiene las últimas jugadas del historial"""
        return self.historial_jugadas[-ultimas:] if len(self.historial_jugadas) > ultimas else self.historial_jugadas

    def get_desglose_ultima_jugada(self):
        """Obtiene el desglose detallado de la última jugada"""
        if not self.historial_jugadas:
            return None

        ultima = self.historial_jugadas[-1]
        return {
            'tipo_mano': ultima.tipo_mano,
            'cartas': [f"{c.valor}{c.get_emoji()}" for c in ultima.cartas_jugadas],
            'chips_base': ultima.chips_base,
            'chips_cartas': ultima.chips_cartas,
            'multiplicador': ultima.multiplicador,
            'total': ultima.puntuacion_total
        }

    def reiniciar_partida_completa(self):
        """Reinicia completamente la partida incluyendo el estado de la baraja"""
        self.score_total = 0
        self.manos_restantes = self.manos_iniciales
        self.historial_jugadas = []
        self.mano_actual = 1

        # Reiniciar blinds si están activados
        if self.usar_blinds and self.gestor_blinds:
            self.gestor_blinds.reiniciar()
            self.objetivo_score = self.gestor_blinds.blind_actual.objetivo_score

        # Reiniciar completamente la baraja
        self.gestor_baraja.reiniciar_para_nueva_partida()

    def get_info_blind_actual(self):
        """Obtiene información del blind actual"""
        if self.usar_blinds and self.gestor_blinds:
            blind = self.gestor_blinds.blind_actual
            progreso = self.gestor_blinds.get_info_progreso()
            return {
                'nombre': blind.nombre,
                'descripcion': blind.descripcion,
                'objetivo': blind.objetivo_score,
                'recompensa': blind.recompensa_dinero,
                'ante': progreso['ante'],
                'blind_tipo': progreso['blind_tipo'],
                'progreso_ante': f"{progreso['blind_numero']}/{progreso['total_blinds_ante']}",
                'dinero_total': progreso['dinero']
            }
        return None
