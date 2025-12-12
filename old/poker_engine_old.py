from collections import Counter
from old.carta_old import Carta

class ManoPoker:
    """Representa una mano de poker y su evaluación"""

    # Ranking de manos de poker (menor a mayor)
    RANKINGS = {
        'carta_alta': 1,
        'par': 2,
        'doble_par': 3,
        'trio': 4,
        'escalera': 5,
        'color': 6,
        'full_house': 7,
        'poker': 8,
        'escalera_color': 9,
        'escalera_real': 10
    }

    # Valores de puntuación según Balatro
    VALORES_MANOS = {
        'carta_alta': {'chips': 5, 'mult': 1},
        'par': {'chips': 10, 'mult': 2},
        'doble_par': {'chips': 20, 'mult': 2},
        'trio': {'chips': 30, 'mult': 3},
        'escalera': {'chips': 30, 'mult': 4},
        'color': {'chips': 35, 'mult': 4},
        'full_house': {'chips': 40, 'mult': 4},
        'poker': {'chips': 60, 'mult': 7},
        'escalera_color': {'chips': 100, 'mult': 8},
        'escalera_real': {'chips': 100, 'mult': 8}
    }

    def __init__(self, cartas):
        self.cartas = cartas[:5]  # Máximo 5 cartas
        self.tipo_mano = None
        self.puntuacion_ranking = 0
        self.cartas_importantes = []  # Cartas que forman la mano
        self.evaluar_mano()

    def evaluar_mano(self):
        """Evalúa qué tipo de mano es"""
        if len(self.cartas) == 0:
            return

        # Primero, marcar todas las cartas como no puntuables
        for carta in self.cartas:
            carta.esPuntuable = False

        # Convertir valores de cartas para evaluación
        valores_numericos = []
        for carta in self.cartas:
            if carta.valor == 'A':
                valores_numericos.append(14)  # As alto
            elif carta.valor == 'K':
                valores_numericos.append(13)
            elif carta.valor == 'Q':
                valores_numericos.append(12)
            elif carta.valor == 'J':
                valores_numericos.append(11)
            else:
                valores_numericos.append(int(carta.valor))

        palos = [carta.palo for carta in self.cartas]

        # Contar repeticiones de valores
        contador_valores = Counter(valores_numericos)
        valores_ordenados = sorted(valores_numericos, reverse=True)

        # Verificar color (flush)
        es_color = len(set(palos)) == 1 and len(self.cartas) == 5

        # Verificar escalera (straight)
        es_escalera = self._es_escalera(valores_ordenados)

        # Verificar escalera real
        if es_escalera and es_color and min(valores_numericos) == 10:
            self.tipo_mano = 'escalera_real'
            self.cartas_importantes = self.cartas[:]
        # Verificar escalera de color
        elif es_escalera and es_color:
            self.tipo_mano = 'escalera_color'
            self.cartas_importantes = self.cartas[:]
        # Verificar poker (4 iguales)
        elif 4 in contador_valores.values():
            self.tipo_mano = 'poker'
            valor_poker = [v for v, c in contador_valores.items() if c == 4][0]
            self.cartas_importantes = [c for c in self.cartas if self._valor_numerico(c) == valor_poker]
        # Verificar full house (3 + 2)
        elif 3 in contador_valores.values() and 2 in contador_valores.values():
            self.tipo_mano = 'full_house'
            valor_trio = [v for v, c in contador_valores.items() if c == 3][0]
            valor_par = [v for v, c in contador_valores.items() if c == 2][0]
            self.cartas_importantes = [c for c in self.cartas if self._valor_numerico(c) in [valor_trio, valor_par]]
        # Verificar color
        elif es_color:
            self.tipo_mano = 'color'
            self.cartas_importantes = self.cartas[:]
        # Verificar escalera
        elif es_escalera:
            self.tipo_mano = 'escalera'
            self.cartas_importantes = self.cartas[:]
        # Verificar trio
        elif 3 in contador_valores.values():
            self.tipo_mano = 'trio'
            valor_trio = [v for v, c in contador_valores.items() if c == 3][0]
            self.cartas_importantes = [c for c in self.cartas if self._valor_numerico(c) == valor_trio]
        # Verificar doble par
        elif list(contador_valores.values()).count(2) == 2:
            self.tipo_mano = 'doble_par'
            valores_pares = [v for v, c in contador_valores.items() if c == 2]
            self.cartas_importantes = [c for c in self.cartas if self._valor_numerico(c) in valores_pares]
        # Verificar par
        elif 2 in contador_valores.values():
            self.tipo_mano = 'par'
            valor_par = [v for v, c in contador_valores.items() if c == 2][0]
            self.cartas_importantes = [c for c in self.cartas if self._valor_numerico(c) == valor_par]
        # Carta alta
        else:
            self.tipo_mano = 'carta_alta'
            self.cartas_importantes = [max(self.cartas, key=lambda c: self._valor_numerico(c))]

        self.puntuacion_ranking = self.RANKINGS.get(self.tipo_mano, 0)

        # Marcar solo las cartas importantes como puntuables
        self._marcar_cartas_puntuables()

    def _es_escalera(self, valores_ordenados):
        """Verifica si los valores forman una escalera"""
        if len(valores_ordenados) != 5:
            return False

        # Escalera normal
        for i in range(4):
            if valores_ordenados[i] - valores_ordenados[i+1] != 1:
                break
        else:
            return True

        # Escalera baja con As (A-2-3-4-5)
        if valores_ordenados == [14, 5, 4, 3, 2]:
            return True

        return False

    def _valor_numerico(self, carta):
        """Convierte el valor de una carta a número"""
        if carta.valor == 'A':
            return 14
        elif carta.valor == 'K':
            return 13
        elif carta.valor == 'Q':
            return 12
        elif carta.valor == 'J':
            return 11
        else:
            return int(carta.valor)

    def calcular_puntuacion(self):
        """Calcula la puntuación base de la mano (estilo Balatro)"""
        if not self.tipo_mano:
            return {'chips': 0, 'mult': 1, 'total': 0}

        base = self.VALORES_MANOS.get(self.tipo_mano, {'chips': 0, 'mult': 1})

        # Agregar chips solo de las cartas puntuables
        chips_cartas = sum(carta.puntaje for carta in self.cartas if carta.esPuntuable)
        chips_totales = base['chips'] + chips_cartas

        # El total es chips * multiplicador
        total = chips_totales * base['mult']

        return {
            'chips': chips_totales,
            'mult': base['mult'],
            'total': total
        }

    def _marcar_cartas_puntuables(self):
        """Marca las cartas importantes como puntuables"""
        # Primero asegurarse de que TODAS las cartas estén marcadas como no puntuables
        for carta in self.cartas:
            carta.esPuntuable = False

        # Luego marcar solo las cartas importantes como puntuables
        for carta in self.cartas_importantes:
            carta.esPuntuable = True

    def __str__(self):
        nombre_mano = self.tipo_mano.replace('_', ' ').title()
        puntuacion = self.calcular_puntuacion()
        return f"{nombre_mano} - {puntuacion['total']} puntos ({puntuacion['chips']} chips × {puntuacion['mult']})"


def evaluar_mejor_mano(cartas_disponibles, max_cartas=5):
    """
    Evalúa la mejor mano posible con las cartas disponibles
    Útil cuando tienes más de 5 cartas y quieres encontrar la mejor combinación
    """
    if len(cartas_disponibles) <= max_cartas:
        return ManoPoker(cartas_disponibles)

    # Si hay más cartas, necesitarías implementar combinaciones
    # Por simplicidad, por ahora usamos las primeras 5
    return ManoPoker(cartas_disponibles[:max_cartas])


# Función de utilidad para testing
def crear_mano_test(valores_palos):
    """
    Crea una mano de test.
    valores_palos es una lista de tuplas (valor, palo)
    Ejemplo: [('A', 'spades'), ('K', 'spades'), ('Q', 'spades'), ('J', 'spades'), ('10', 'spades')]
    """
    cartas = []
    for valor, palo in valores_palos:
        puntajes = {'A': 11, 'K': 10, 'Q': 10, 'J': 10}
        puntaje = puntajes.get(valor, int(valor) if valor.isdigit() else 10)
        cartas.append(Carta(valor, puntaje, palo))
    return ManoPoker(cartas)
