from collections import Counter
from .carta import Carta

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
                valores_numericos.append(14)
            elif carta.valor in ['J', 'Q', 'K']:
                valores_numericos.append({'J': 11, 'Q': 12, 'K': 13}[carta.valor])
            else:
                valores_numericos.append(int(carta.valor))

        # Contar valores y palos
        conteo_valores = Counter(valores_numericos)
        conteo_palos = Counter([carta.palo for carta in self.cartas])

        valores_ordenados = sorted(valores_numericos, reverse=True)
        es_color = len(conteo_palos) == 1 and len(self.cartas) == 5  # CORREGIDO: Color requiere exactamente 5 cartas
        es_escalera = self._es_escalera(valores_ordenados)

        # Escalera real
        if es_escalera and es_color and valores_ordenados == [14, 13, 12, 11, 10]:
            self.tipo_mano = 'escalera_real'
            self.cartas_importantes = self.cartas[:]
            for carta in self.cartas:
                carta.esPuntuable = True

        # Escalera de color
        elif es_escalera and es_color:
            self.tipo_mano = 'escalera_color'
            self.cartas_importantes = self.cartas[:]
            for carta in self.cartas:
                carta.esPuntuable = True

        # Poker (4 iguales)
        elif 4 in conteo_valores.values():
            self.tipo_mano = 'poker'
            valor_poker = [v for v, c in conteo_valores.items() if c == 4][0]
            self.cartas_importantes = [c for c in self.cartas if self._valor_numerico(c) == valor_poker]
            for carta in self.cartas_importantes:
                carta.esPuntuable = True

        # Full House (3 + 2)
        elif 3 in conteo_valores.values() and 2 in conteo_valores.values():
            self.tipo_mano = 'full_house'
            valor_trio = [v for v, c in conteo_valores.items() if c == 3][0]
            valor_par = [v for v, c in conteo_valores.items() if c == 2][0]
            self.cartas_importantes = [c for c in self.cartas if
                                     self._valor_numerico(c) in [valor_trio, valor_par]]
            for carta in self.cartas_importantes:
                carta.esPuntuable = True

        # Color (5 del mismo palo)
        elif es_color:
            self.tipo_mano = 'color'
            self.cartas_importantes = self.cartas[:]
            for carta in self.cartas:
                carta.esPuntuable = True

        # Escalera
        elif es_escalera:
            self.tipo_mano = 'escalera'
            self.cartas_importantes = self.cartas[:]
            for carta in self.cartas:
                carta.esPuntuable = True

        # Trío
        elif 3 in conteo_valores.values():
            self.tipo_mano = 'trio'
            valor_trio = [v for v, c in conteo_valores.items() if c == 3][0]
            self.cartas_importantes = [c for c in self.cartas if self._valor_numerico(c) == valor_trio]
            for carta in self.cartas_importantes:
                carta.esPuntuable = True

        # Doble par
        elif list(conteo_valores.values()).count(2) == 2:
            self.tipo_mano = 'doble_par'
            valores_pares = [v for v, c in conteo_valores.items() if c == 2]
            self.cartas_importantes = [c for c in self.cartas if self._valor_numerico(c) in valores_pares]
            for carta in self.cartas_importantes:
                carta.esPuntuable = True

        # Par
        elif 2 in conteo_valores.values():
            self.tipo_mano = 'par'
            valor_par = [v for v, c in conteo_valores.items() if c == 2][0]
            self.cartas_importantes = [c for c in self.cartas if self._valor_numerico(c) == valor_par]
            for carta in self.cartas_importantes:
                carta.esPuntuable = True

        # Carta alta
        else:
            self.tipo_mano = 'carta_alta'
            # Solo la carta más alta puntúa
            carta_mas_alta = max(self.cartas, key=lambda c: self._valor_numerico(c))
            self.cartas_importantes = [carta_mas_alta]
            carta_mas_alta.esPuntuable = True

        self.puntuacion_ranking = self.RANKINGS.get(self.tipo_mano, 0)

    def _valor_numerico(self, carta):
        """Convierte el valor de una carta a su equivalente numérico"""
        if carta.valor == 'A':
            return 14
        elif carta.valor in ['J', 'Q', 'K']:
            return {'J': 11, 'Q': 12, 'K': 13}[carta.valor]
        else:
            return int(carta.valor)

    def _es_escalera(self, valores_ordenados):
        """Verifica si los valores forman una escalera"""
        if len(valores_ordenados) < 5:
            return False

        # Verificar escalera normal
        for i in range(len(valores_ordenados) - 1):
            if valores_ordenados[i] - valores_ordenados[i + 1] != 1:
                break
        else:
            return True

        # Verificar escalera baja con As (A, 5, 4, 3, 2)
        if valores_ordenados == [14, 5, 4, 3, 2]:
            return True

        return False

    def obtener_chips_mano(self):
        """Retorna los chips base de la mano"""
        return self.VALORES_MANOS.get(self.tipo_mano, {}).get('chips', 0)

    def obtener_multiplicador_mano(self):
        """Retorna el multiplicador base de la mano"""
        return self.VALORES_MANOS.get(self.tipo_mano, {}).get('mult', 1)

    def __str__(self):
        cartas_str = ", ".join([f"{c.valor}{c.get_emoji()}" for c in self.cartas])
        return f"{self.tipo_mano.replace('_', ' ').title()}: {cartas_str}"
