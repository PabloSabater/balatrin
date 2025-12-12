"""
Sistema de gestión de baraja persistente para Balatro
Mantiene el estado de las cartas a lo largo de toda la partida
"""
import random
from ..core.carta import Carta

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

        # Inicializar la baraja
        self._inicializar_baraja()

        # NUEVO: Robar la mano inicial automáticamente
        self.robar_mano_inicial()

    def _inicializar_baraja(self):
        """Inicializa la baraja completa con estados"""
        mazo_completo = Carta.crear_mazo_completo(self.palos)

        for i, carta in enumerate(mazo_completo):
            carta_id = f"{carta.valor}_{carta.palo}_{i}"
            estado = EstadoCarta(carta)
            self.cartas_estado[carta_id] = estado
            self.mazo_disponible.append(carta_id)

        # Mezclar el mazo
        random.shuffle(self.mazo_disponible)

    def robar_mano_inicial(self):
        """Roba la mano inicial de cartas"""
        self.mano_actual = []

        for _ in range(min(self.tamano_mano, len(self.mazo_disponible))):
            carta_id = self.mazo_disponible.pop()
            estado = self.cartas_estado[carta_id]
            estado.en_mano = True
            estado.en_mazo = False
            self.mano_actual.append(carta_id)

    def obtener_cartas_mano(self):
        """Retorna las cartas actuales en la mano"""
        cartas = []
        for carta_id in self.mano_actual:
            estado = self.cartas_estado[carta_id]
            cartas.append(estado.obtener_carta_modificada())
        return cartas

    def jugar_cartas(self, cartas_seleccionadas):
        """Marca las cartas seleccionadas como jugadas"""
        cartas_jugadas = []
        for carta in cartas_seleccionadas:
            # Encontrar el ID de la carta en la mano
            carta_id = self._encontrar_carta_id_en_mano(carta)
            if carta_id:
                # Marcar como jugada
                self.cartas_estado[carta_id].jugar_carta()
                cartas_jugadas.append(carta_id)
                # Remover de la mano
                if carta_id in self.mano_actual:
                    self.mano_actual.remove(carta_id)

        return cartas_jugadas

    def descartar_cartas(self, cartas_descartadas):
        """Procesa las cartas que fueron descartadas"""
        cartas_ids_descartadas = []

        for carta in cartas_descartadas:
            # Encontrar el ID de la carta en la mano
            carta_id = self._encontrar_carta_id_en_mano(carta)
            if carta_id:
                # Marcar como descartada
                self.cartas_estado[carta_id].descartar_carta()
                cartas_ids_descartadas.append(carta_id)

                # Remover de la mano
                if carta_id in self.mano_actual:
                    self.mano_actual.remove(carta_id)

        # Robar nuevas cartas para llenar la mano
        # self._completar_mano()

        return cartas_ids_descartadas

    def completar_mano(self):
        """Completa la mano hasta el tamaño máximo robando del mazo"""
        cartas_necesarias = self.tamano_mano - len(self.mano_actual)
        cartas_robadas = []

        for _ in range(min(cartas_necesarias, len(self.mazo_disponible))):
            carta_id = self.mazo_disponible.pop()
            estado = self.cartas_estado[carta_id]
            estado.en_mano = True
            estado.en_mazo = False
            self.mano_actual.append(carta_id)
            cartas_robadas.append(estado.obtener_carta_modificada())

        return cartas_robadas

    def obtener_estadisticas(self):
        """Retorna estadísticas de la baraja"""
        total_cartas = len(self.cartas_estado)
        cartas_en_mano = len(self.mano_actual)
        cartas_en_mazo = len(self.mazo_disponible)

        total_jugadas = sum(estado.veces_jugada for estado in self.cartas_estado.values())
        total_descartadas = sum(estado.veces_descartada for estado in self.cartas_estado.values())

        return {
            'total_cartas': total_cartas,
            'cartas_en_mano': cartas_en_mano,
            'cartas_en_mazo': cartas_en_mazo,
            'total_jugadas': total_jugadas,
            'total_descartadas': total_descartadas
        }

    def _encontrar_carta_id_en_mano(self, carta_objetivo):
        """Encuentra el ID de una carta específica en la mano actual"""
        for carta_id in self.mano_actual:
            estado = self.cartas_estado[carta_id]
            carta_actual = estado.carta
            if (carta_actual.valor == carta_objetivo.valor and
                carta_actual.palo == carta_objetivo.palo):
                return carta_id
        return None
