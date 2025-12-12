"""
Sistema de Ordenación y Descartes para Balatro
Maneja la organización de cartas y el sistema de descartes con límites
"""

from carta import Carta
from poker_engine_old import ManoPoker

class OrdenadorCartas:
    """Maneja la ordenación de cartas por diferentes criterios"""

    # Orden de valores DESCENDENTE (As a 2) - como en Balatro
    ORDEN_VALORES = {'A': 14, 'K': 13, 'Q': 12, 'J': 11, '10': 10, '9': 9, '8': 8,
                     '7': 7, '6': 6, '5': 5, '4': 4, '3': 3, '2': 2}

    # Orden de palos ESPECÍFICO: Picas, Corazones, Tréboles, Diamantes
    ORDEN_PALOS = {'spades': 1, 'hearts': 2, 'clubs': 3, 'diamonds': 4}

    @staticmethod
    def get_valor_numerico(carta):
        """Convierte el valor de una carta a número para ordenación"""
        return OrdenadorCartas.ORDEN_VALORES.get(carta.valor, 0)

    @staticmethod
    def get_orden_palo(carta):
        """Convierte el palo de una carta a número para ordenación"""
        return OrdenadorCartas.ORDEN_PALOS.get(carta.palo, 0)

    @staticmethod
    def ordenar_por_rank(cartas):
        """
        Ordena por RANK (valor) descendente: A, K, Q, J, 10...2
        Si hay cartas del mismo valor, ordena por palo: Picas, Corazones, Tréboles, Diamantes
        """
        return sorted(cartas,
                     key=lambda c: (OrdenadorCartas.get_valor_numerico(c),
                                   OrdenadorCartas.get_orden_palo(c)),
                     reverse=True)  # Descendente: A primero, 2 último

    @staticmethod
    def ordenar_por_palo(cartas):
        """
        Ordena por PALO: Picas, Corazones, Tréboles, Diamantes
        Dentro de cada palo, ordena por rank descendente: A, K, Q, J, 10...2
        """
        return sorted(cartas,
                     key=lambda c: (OrdenadorCartas.get_orden_palo(c),
                                   -OrdenadorCartas.get_valor_numerico(c)))  # Palo ascendente, valor descendente

    # Métodos deprecados - mantener compatibilidad pero no usar
    @staticmethod
    def ordenar_por_valor(cartas, ascendente=True):
        """DEPRECADO: Usar ordenar_por_rank()"""
        return OrdenadorCartas.ordenar_por_rank(cartas)

    @staticmethod
    def ordenar_por_palo_y_valor(cartas, ascendente=True):
        """DEPRECADO: Usar ordenar_por_palo()"""
        return OrdenadorCartas.ordenar_por_palo(cartas)

    @staticmethod
    def ordenar_por_valor_y_palo(cartas, ascendente=True):
        """DEPRECADO: Usar ordenar_por_rank()"""
        return OrdenadorCartas.ordenar_por_rank(cartas)

    @staticmethod
    def agrupar_por_valor(cartas):
        """Agrupa cartas por valor, útil para detectar pares, tríos, etc."""
        grupos = {}
        for carta in cartas:
            valor = carta.valor
            if valor not in grupos:
                grupos[valor] = []
            grupos[valor].append(carta)
        return grupos

    @staticmethod
    def agrupar_por_palo(cartas):
        """Agrupa cartas por palo, útil para detectar colores"""
        grupos = {}
        for carta in cartas:
            palo = carta.palo
            if palo not in grupos:
                grupos[palo] = []
            grupos[palo].append(carta)
        return grupos


class SistemaDescartes:
    """Maneja el sistema de descartes con límites como en Balatro"""

    def __init__(self, max_descartes=3):
        self.max_descartes = max_descartes
        self.descartes_restantes = max_descartes
        self.cartas_descartadas = []
        self.historial_descartes = []

    def puede_descartar(self):
        """Verifica si aún se pueden hacer descartes"""
        return self.descartes_restantes > 0

    def descartar_cartas(self, cartas_a_descartar, mano_actual):
        """
        Descarta cartas específicas de la mano
        Retorna la nueva mano y las cartas descartadas
        """
        if not self.puede_descartar():
            raise ValueError("No quedan descartes disponibles")

        if len(cartas_a_descartar) == 0:
            raise ValueError("Debes seleccionar al menos una carta para descartar")

        # Verificar que todas las cartas están en la mano
        for carta in cartas_a_descartar:
            if carta not in mano_actual:
                raise ValueError(f"La carta {carta} no está en la mano actual")

        # Realizar el descarte
        nueva_mano = [carta for carta in mano_actual if carta not in cartas_a_descartar]

        # Actualizar estado
        self.cartas_descartadas.extend(cartas_a_descartar)
        self.historial_descartes.append(cartas_a_descartar.copy())
        self.descartes_restantes -= 1

        return nueva_mano, cartas_a_descartar

    def robar_cartas(self, mazo, num_cartas):
        """Roba cartas del mazo para completar la mano"""
        cartas_robadas = []
        for _ in range(min(num_cartas, len(mazo))):
            if mazo:
                cartas_robadas.append(mazo.pop())
        return cartas_robadas

    def resetear_descartes(self):
        """Resetea los descartes para una nueva ronda"""
        self.descartes_restantes = self.max_descartes
        self.cartas_descartadas = []
        self.historial_descartes = []

    def get_info_descartes(self):
        """Retorna información actual sobre los descartes"""
        return {
            'restantes': self.descartes_restantes,
            'maximo': self.max_descartes,
            'usados': self.max_descartes - self.descartes_restantes,
            'cartas_descartadas_total': len(self.cartas_descartadas),
            'historial': self.historial_descartes.copy()
        }


class GestorMano:
    """Maneja una mano de cartas con funcionalidades de ordenación y descarte"""

    def __init__(self, cartas_iniciales, max_descartes=3):
        self.cartas = cartas_iniciales.copy()
        self.ordenador = OrdenadorCartas()
        self.sistema_descartes = SistemaDescartes(max_descartes)
        self.cartas_seleccionadas = []
        self.modo_ordenacion = 'rank'  # Solo 'rank' o 'palo'

    def seleccionar_carta(self, carta):
        """Selecciona/deselecciona una carta"""
        if carta in self.cartas_seleccionadas:
            self.cartas_seleccionadas.remove(carta)
        else:
            self.cartas_seleccionadas.append(carta)

    def limpiar_seleccion(self):
        """Limpia todas las cartas seleccionadas"""
        self.cartas_seleccionadas = []

    def descartar_seleccionadas(self, mazo):
        """Descarta las cartas seleccionadas y roba nuevas del mazo"""
        if not self.cartas_seleccionadas:
            raise ValueError("No hay cartas seleccionadas para descartar")

        # Realizar descarte
        nueva_mano, descartadas = self.sistema_descartes.descartar_cartas(
            self.cartas_seleccionadas, self.cartas
        )

        # Robar nuevas cartas
        cartas_robadas = self.sistema_descartes.robar_cartas(
            mazo, len(descartadas)
        )

        # Actualizar mano
        self.cartas = nueva_mano + cartas_robadas
        self.limpiar_seleccion()

        # Re-ordenar si es necesario
        self.aplicar_ordenacion()

        return descartadas, cartas_robadas

    def cambiar_ordenacion(self, modo):
        """Cambia el modo de ordenación y re-ordena las cartas"""
        if modo in ['rank', 'palo']:
            self.modo_ordenacion = modo
            self.aplicar_ordenacion()

    def aplicar_ordenacion(self):
        """Aplica la ordenación actual a las cartas"""
        if self.modo_ordenacion == 'rank':
            self.cartas = self.ordenador.ordenar_por_rank(self.cartas)
        elif self.modo_ordenacion == 'palo':
            self.cartas = self.ordenador.ordenar_por_palo(self.cartas)

    def evaluar_mano_seleccionada(self):
        """Evalúa la mano de poker con las cartas seleccionadas"""
        if len(self.cartas_seleccionadas) == 0:
            return None
        return ManoPoker(self.cartas_seleccionadas)

    def evaluar_mejor_mano_posible(self):
        """Encuentra la mejor mano posible con todas las cartas disponibles"""
        if len(self.cartas) <= 5:
            return ManoPoker(self.cartas)

        # Para simplicidad, evaluamos todas las combinaciones de 5 cartas
        # En una implementación completa, usarías itertools.combinations
        mejor_mano = None
        mejor_puntuacion = 0

        # Por ahora, evalúa las primeras 5 cartas
        # TODO: Implementar evaluación de todas las combinaciones
        mano_test = ManoPoker(self.cartas[:5])
        return mano_test

    def get_info_completa(self):
        """Retorna información completa sobre el estado de la mano"""
        return {
            'num_cartas': len(self.cartas),
            'cartas_seleccionadas': len(self.cartas_seleccionadas),
            'modo_ordenacion': self.modo_ordenacion,
            'descartes': self.sistema_descartes.get_info_descartes(),
            'puede_descartar': self.sistema_descartes.puede_descartar(),
            'mano_seleccionada': self.evaluar_mano_seleccionada()
        }


# Funciones de utilidad para testing
def crear_mano_test_ordenacion():
    """Crea una mano desordenada para probar la ordenación"""
    cartas_test = [
        ('K', 'hearts'), ('2', 'spades'), ('A', 'clubs'), ('7', 'diamonds'),
        ('Q', 'hearts'), ('3', 'spades'), ('J', 'clubs'), ('9', 'diamonds')
    ]

    cartas = []
    for valor, palo in cartas_test:
        puntajes = {'A': 11, 'K': 10, 'Q': 10, 'J': 10}
        puntaje = puntajes.get(valor, int(valor) if valor.isdigit() else 10)
        cartas.append(Carta(valor, puntaje, palo))

    return cartas

def demo_ordenacion():
    """Demuestra las diferentes opciones de ordenación"""
    print("🃏 DEMO - SISTEMA DE ORDENACIÓN")
    print("=" * 40)

    cartas = crear_mano_test_ordenacion()
    ordenador = OrdenadorCartas()

    print("Cartas originales:")
    for carta in cartas:
        print(f"  {carta}")

    print(f"\n📊 Ordenar por valor:")
    cartas_valor = ordenador.ordenar_por_rank(cartas)
    for carta in cartas_valor:
        print(f"  {carta}")

    print(f"\n🎨 Ordenar por palo:")
    cartas_palo = ordenador.ordenar_por_palo(cartas)
    for carta in cartas_palo:
        print(f"  {carta}")

    print(f"\n🎯 Ordenar por palo y valor:")
    cartas_palo_valor = ordenador.ordenar_por_palo(cartas)
    for carta in cartas_palo_valor:
        print(f"  {carta}")

if __name__ == '__main__':
    demo_ordenacion()
