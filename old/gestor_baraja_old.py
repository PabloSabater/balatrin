"""
Sistema de gestión de baraja persistente para Balatro
Mantiene el estado de las cartas a lo largo de toda la partida
"""
import random
from carta import Carta

class EstadoCarta:
    """Representa el estado de una carta en la partida"""
    def __init__(self, carta):
        self.carta = carta
        self.modificadores = []  # Lista de modificadores aplicados (para futuro)
        self.veces_jugada = 0
        self.veces_descartada = 0
        self.en_mano = False
        self.en_mazo = True

    def aplicar_modificador(self, modificador):
        """Aplica un modificador a la carta (para futuro)"""
        self.modificadores.append(modificador)

    def obtener_carta_modificada(self):
        """Retorna la carta con todos sus modificadores aplicados"""
        carta_final = self.carta
        # Aquí aplicaríamos los modificadores en el futuro
        return carta_final

    def jugar_carta(self):
        """Marca que la carta fue jugada"""
        self.veces_jugada += 1
        self.en_mano = False
        self.en_mazo = True  # Vuelve al mazo después de ser jugada

    def descartar_carta(self):
        """Marca que la carta fue descartada"""
        self.veces_descartada += 1
        self.en_mano = False
        self.en_mazo = True  # Vuelve al mazo después de ser descartada

class GestorBaraja:
    """Gestiona el estado persistente de la baraja durante toda la partida"""

    def __init__(self, tamano_mano=8, palos=None):
        self.tamano_mano = tamano_mano
        self.palos = palos

        # Estado de la baraja
        self.cartas_estado = {}  # Dict: carta_id -> EstadoCarta
        self.mano_actual = []    # Lista de cartas en la mano actual
        self.mazo_disponible = [] # Lista de cartas disponibles para robar

        # Estadísticas
        self.total_cartas_originales = 0
        self.cartas_jugadas_esta_partida = []
        self.cartas_descartadas_esta_partida = []

        # Inicializar baraja
        self._crear_baraja_inicial()

    def _crear_baraja_inicial(self):
        """Crea la baraja inicial completa"""
        mazo_completo = Carta.crear_mazo_completo(self.palos)
        self.total_cartas_originales = len(mazo_completo)

        for i, carta in enumerate(mazo_completo):
            carta_id = f"{carta.valor}_{carta.palo}_{i}"
            estado = EstadoCarta(carta)
            self.cartas_estado[carta_id] = estado
            self.mazo_disponible.append(carta_id)

        # Mezclar y repartir mano inicial
        self._mezclar_mazo()
        self._repartir_mano_inicial()

    def _mezclar_mazo(self):
        """Mezcla las cartas disponibles en el mazo"""
        random.shuffle(self.mazo_disponible)

    def _repartir_mano_inicial(self):
        """Reparte la mano inicial"""
        self.mano_actual = []
        cartas_a_repartir = min(self.tamano_mano, len(self.mazo_disponible))

        for _ in range(cartas_a_repartir):
            if self.mazo_disponible:
                carta_id = self.mazo_disponible.pop()
                self.cartas_estado[carta_id].en_mano = True
                self.cartas_estado[carta_id].en_mazo = False
                self.mano_actual.append(carta_id)

    def obtener_mano_actual(self):
        """Retorna la lista de cartas actuales en la mano"""
        cartas = []
        for carta_id in self.mano_actual:
            estado = self.cartas_estado[carta_id]
            carta_modificada = estado.obtener_carta_modificada()
            cartas.append(carta_modificada)
        return cartas

    def obtener_cartas_mazo_restante(self):
        """Retorna las cartas que aún están en el mazo (para mostrar contador)"""
        cartas = []
        for carta_id in self.mazo_disponible:
            estado = self.cartas_estado[carta_id]
            carta_modificada = estado.obtener_carta_modificada()
            cartas.append(carta_modificada)
        return cartas

    def jugar_cartas(self, cartas_jugadas):
        """Procesa las cartas que fueron jugadas"""
        cartas_ids_jugadas = []

        for carta in cartas_jugadas:
            # Encontrar el ID de la carta en la mano
            carta_id = self._encontrar_carta_id_en_mano(carta)
            if carta_id:
                # Marcar como jugada
                self.cartas_estado[carta_id].jugar_carta()
                self.cartas_jugadas_esta_partida.append(carta_id)
                cartas_ids_jugadas.append(carta_id)

                # Remover de la mano
                if carta_id in self.mano_actual:
                    self.mano_actual.remove(carta_id)

        # Robar nuevas cartas para llenar la mano
        self._completar_mano()

        return cartas_ids_jugadas

    def descartar_cartas(self, cartas_descartadas):
        """Procesa las cartas que fueron descartadas"""
        cartas_ids_descartadas = []

        for carta in cartas_descartadas:
            # Encontrar el ID de la carta en la mano
            carta_id = self._encontrar_carta_id_en_mano(carta)
            if carta_id:
                # Marcar como descartada
                self.cartas_estado[carta_id].descartar_carta()
                self.cartas_descartadas_esta_partida.append(carta_id)
                cartas_ids_descartadas.append(carta_id)

                # Remover de la mano
                if carta_id in self.mano_actual:
                    self.mano_actual.remove(carta_id)

        # Robar nuevas cartas para llenar la mano
        self._completar_mano()

        return cartas_ids_descartadas

    def _encontrar_carta_id_en_mano(self, carta_objetivo):
        """Encuentra el ID de una carta específica en la mano actual"""
        for carta_id in self.mano_actual:
            estado = self.cartas_estado[carta_id]
            carta_actual = estado.carta
            if (carta_actual.valor == carta_objetivo.valor and
                carta_actual.palo == carta_objetivo.palo):
                return carta_id
        return None

    def _completar_mano(self):
        """Roba cartas del mazo para completar la mano al tamaño objetivo"""
        cartas_necesarias = self.tamano_mano - len(self.mano_actual)
        cartas_robadas = 0

        while cartas_robadas < cartas_necesarias and self.mazo_disponible:
            carta_id = self.mazo_disponible.pop()
            self.cartas_estado[carta_id].en_mano = True
            self.cartas_estado[carta_id].en_mazo = False
            self.mano_actual.append(carta_id)
            cartas_robadas += 1

    def nueva_mano_para_blind(self):
        """Prepara una nueva mano para el siguiente blind (resetea baraja completa)"""
        # CORREGIDO: Devolver TODAS las cartas al mazo disponible para el nuevo blind
        self.mazo_disponible = []
        self.mano_actual = []

        # Resetear el estado de todas las cartas para el nuevo blind
        for carta_id, estado in self.cartas_estado.items():
            estado.en_mano = False
            estado.en_mazo = True
            self.mazo_disponible.append(carta_id)

        # Limpiar listas de cartas jugadas/descartadas del blind anterior
        self.cartas_jugadas_esta_partida = []
        self.cartas_descartadas_esta_partida = []

        # Mezclar y repartir nueva mano
        self._mezclar_mazo()
        self._repartir_mano_inicial()

    def obtener_estadisticas_baraja(self):
        """Retorna estadísticas de la baraja"""
        cartas_en_mano = len(self.mano_actual)
        cartas_en_mazo = len(self.mazo_disponible)
        total_cartas_jugadas = len(self.cartas_jugadas_esta_partida)
        total_cartas_descartadas = len(self.cartas_descartadas_esta_partida)

        # Contar cartas con modificadores (para futuro)
        cartas_modificadas = sum(1 for estado in self.cartas_estado.values()
                               if len(estado.modificadores) > 0)

        return {
            'cartas_en_mano': cartas_en_mano,
            'cartas_en_mazo': cartas_en_mazo,
            'total_cartas': self.total_cartas_originales,
            'cartas_jugadas_partida': total_cartas_jugadas,
            'cartas_descartadas_partida': total_cartas_descartadas,
            'cartas_modificadas': cartas_modificadas
        }

    def obtener_info_detallada(self):
        """Retorna información detallada para debug/interfaz"""
        estadisticas = self.obtener_estadisticas_baraja()

        # Top 5 cartas más jugadas
        cartas_mas_jugadas = sorted(
            [(estado.carta, estado.veces_jugada) for estado in self.cartas_estado.values()],
            key=lambda x: x[1], reverse=True
        )[:5]

        # Top 5 cartas más descartadas
        cartas_mas_descartadas = sorted(
            [(estado.carta, estado.veces_descartada) for estado in self.cartas_estado.values()],
            key=lambda x: x[1], reverse=True
        )[:5]

        return {
            'estadisticas': estadisticas,
            'cartas_mas_jugadas': cartas_mas_jugadas,
            'cartas_mas_descartadas': cartas_mas_descartadas
        }

    def reiniciar_para_nueva_partida(self):
        """Reinicia completamente el estado para una nueva partida"""
        self.cartas_jugadas_esta_partida = []
        self.cartas_descartadas_esta_partida = []

        # Reiniciar estado de todas las cartas
        for estado in self.cartas_estado.values():
            estado.modificadores = []
            estado.veces_jugada = 0
            estado.veces_descartada = 0
            estado.en_mano = False
            estado.en_mazo = True

        # Recrear mazo disponible
        self.mazo_disponible = list(self.cartas_estado.keys())
        self.mano_actual = []

        # Repartir nueva mano inicial
        self._mezclar_mazo()
        self._repartir_mano_inicial()
