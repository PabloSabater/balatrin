class Carta:
    # Definición de valores y puntajes
    VALORES = ['A'] + [str(n) for n in range(2, 11)] + ['J', 'Q', 'K']
    PUNTAJES = {'A': 11, 'J': 10, 'Q': 10, 'K': 10}

    # Emojis para cada palo
    EMOJIS_PALOS = {
        'spades': '♠️',
        'hearts': '♥️',
        'diamonds': '♦️',
        'clubs': '♣️'
    }

    # Colores para cada palo - nuevos colores personalizados
    COLORES_PALOS = {
        'spades': (6, 8, 12),         # Negro
        'hearts': (193, 0, 2),    # Rojo
        'diamonds': (255, 66, 1),   # Naranja
        'clubs': (0, 42, 99)       # Azul
    }

    def __init__(self, valor, puntaje, palo):
        self.valor = valor
        self.puntaje = puntaje
        self.palo = palo
        self.esPuntuable = True  # Nueva propiedad para controlar si la carta puntúa

    def __str__(self):
        emoji = self.EMOJIS_PALOS.get(self.palo, '')
        return f"{self.valor}{emoji}"

    def __eq__(self, other):
        """Compara dos cartas por valor y palo"""
        if not isinstance(other, Carta):
            return False
        return self.valor == other.valor and self.palo == other.palo

    def __hash__(self):
        """Permite usar cartas como claves de diccionario o en sets"""
        return hash((self.valor, self.palo))

    def __repr__(self):
        """Representación para debug"""
        return f"Carta('{self.valor}', {self.puntaje}, '{self.palo}')"

    def get_emoji(self):
        """Retorna el emoji del palo de la carta"""
        return self.EMOJIS_PALOS.get(self.palo, '')

    def get_color(self):
        """Retorna el color RGB del palo de la carta"""
        return self.COLORES_PALOS.get(self.palo, (0, 0, 0))

    @classmethod
    def crear_mazo_completo(cls, palos=None):
        """Crea un mazo completo de 52 cartas o solo de los palos indicados"""
        if palos is None:
            palos = ['spades', 'hearts', 'diamonds', 'clubs']
        mazo = []
        for palo in palos:
            for valor in cls.VALORES:
                puntaje = cls.PUNTAJES.get(valor, int(valor) if valor.isdigit() else 10)
                mazo.append(cls(valor, puntaje, palo))
        return mazo
