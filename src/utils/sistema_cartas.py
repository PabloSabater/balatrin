"""
Sistema de Ordenación y Descartes para Balatro
Maneja la organización de cartas y el sistema de descartes con límites
"""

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


class GestorMano:
    """Gestiona la selección y descarte de cartas en la mano"""

    def __init__(self, cartas=None, max_descartes=3):
        """
        Constructor compatible con el código original
        cartas: lista de cartas en la mano
        max_descartes: número máximo de descartes permitidos
        """
        self.cartas = cartas or []
        self.limite_descartes = max_descartes
        self.descartes_usados = 0
        self.cartas_seleccionadas = []
        self.modo_ordenacion = 'rank'  # Modo por defecto

        # Sistema de descartes para compatibilidad
        self.sistema_descartes = self

    def puede_descartar(self):
        """Verifica si aún se pueden hacer descartes"""
        return self.descartes_usados < self.limite_descartes

    def descartes_restantes(self):
        """Retorna el número de descartes restantes"""
        return max(0, self.limite_descartes - self.descartes_usados)

    def usar_descarte(self):
        """Usa un descarte si está disponible"""
        if self.puede_descartar():
            self.descartes_usados += 1
            return True
        return False

    def resetear_descartes(self):
        """Resetea el contador de descartes para una nueva ronda"""
        self.descartes_usados = 0

    def seleccionar_carta(self, carta_o_indice):
        """Selecciona una carta por objeto carta o índice - respeta límite de 5 cartas"""
        if isinstance(carta_o_indice, int):
            # Es un índice
            if 0 <= carta_o_indice < len(self.cartas):
                carta = self.cartas[carta_o_indice]
            else:
                return False
        else:
            # Es un objeto carta
            carta = carta_o_indice

        if carta not in self.cartas_seleccionadas and len(self.cartas_seleccionadas) < 5:
            self.cartas_seleccionadas.append(carta)
            return True
        return False

    def deseleccionar_carta(self, carta_o_indice):
        """Deselecciona una carta por objeto carta o índice"""
        if isinstance(carta_o_indice, int):
            # Es un índice
            if 0 <= carta_o_indice < len(self.cartas):
                carta = self.cartas[carta_o_indice]
            else:
                return False
        else:
            # Es un objeto carta
            carta = carta_o_indice

        if carta in self.cartas_seleccionadas:
            self.cartas_seleccionadas.remove(carta)
            return True
        return False

    def toggle_seleccion(self, indice):
        """Alterna la selección de una carta"""
        if indice in self.cartas_seleccionadas:
            self.deseleccionar_carta(indice)
        else:
            if len(self.cartas_seleccionadas) < 5:  # Máximo 5 cartas
                self.cartas_seleccionadas.append(indice)

    def limpiar_seleccion(self):
        """Limpia todas las selecciones"""
        self.cartas_seleccionadas.clear()

    def evaluar_mano_seleccionada(self):
        """Evalúa la mano de poker con las cartas seleccionadas"""
        if len(self.cartas_seleccionadas) == 0:
            return None

        from ..core.poker_engine import ManoPoker
        return ManoPoker(self.cartas_seleccionadas)

    def get_info_descartes(self):
        """Retorna información sobre los descartes"""
        return {
            'restantes': self.descartes_restantes(),
            'maximo': self.limite_descartes,
            'usados': self.descartes_usados
        }

    def obtener_cartas_seleccionadas(self):
        """Retorna las cartas actualmente seleccionadas"""
        return self.cartas_seleccionadas

    def obtener_cartas(self):
        """Retorna todas las cartas en la mano"""
        return self.cartas

    def alternar_seleccion(self, indice):
        """Alterna la selección de una carta por índice - respeta límite de 5 cartas"""
        if 0 <= indice < len(self.cartas):
            carta = self.cartas[indice]
            if carta in self.cartas_seleccionadas:
                self.deseleccionar_carta(carta)
                return True  # Operación exitosa (deselección)
            else:
                # Solo seleccionar si no hemos alcanzado el límite de 5 cartas
                if len(self.cartas_seleccionadas) < 5:
                    self.seleccionar_carta(carta)
                    return True  # Operación exitosa (selección)
                else:
                    return False  # No se pudo seleccionar (límite alcanzado)
        return False  # Índice inválido

    @property
    def indices_seleccionados(self):
        """Retorna los índices de las cartas seleccionadas"""
        indices = []
        for i, carta in enumerate(self.cartas):
            if carta in self.cartas_seleccionadas:
                indices.append(i)
        return indices

    @property
    def tipo_ordenacion(self):
        """Retorna el tipo de ordenación actual"""
        if self.modo_ordenacion == 'rank':
            return 'valor'
        elif self.modo_ordenacion == 'palo':
            return 'palo'
        elif self.modo_ordenacion == 'puntuable':
            return 'puntuable'
        return self.modo_ordenacion

    def cambiar_ordenacion(self, nuevo_tipo):
        """Cambia el tipo de ordenación"""
        if nuevo_tipo == 'valor':
            self.modo_ordenacion = 'rank'
        elif nuevo_tipo == 'palo':
            self.modo_ordenacion = 'palo'
        elif nuevo_tipo == 'puntuable':
            self.modo_ordenacion = 'puntuable'
        else:
            self.modo_ordenacion = nuevo_tipo

        self.aplicar_ordenacion()

    def aplicar_ordenacion(self):
        """Aplica la ordenación actual a las cartas"""
        if self.modo_ordenacion == 'rank':
            self.cartas = OrdenadorCartas.ordenar_por_rank(self.cartas)
        elif self.modo_ordenacion == 'palo':
            self.cartas = OrdenadorCartas.ordenar_por_palo(self.cartas)
        elif self.modo_ordenacion == 'puntuable':
            # Ordenar por cartas puntuables primero, luego por valor
            self.cartas = sorted(self.cartas,
                               key=lambda c: (not c.esPuntuable, -OrdenadorCartas.get_valor_numerico(c)))

class UtilsCartas:
    """Utilidades generales para el manejo de cartas"""

    @staticmethod
    def filtrar_por_palo(cartas, palo):
        """Filtra cartas por palo específico"""
        return [carta for carta in cartas if carta.palo == palo]

    @staticmethod
    def filtrar_por_valor(cartas, valor):
        """Filtra cartas por valor específico"""
        return [carta for carta in cartas if carta.valor == valor]

    @staticmethod
    def agrupar_por_palo(cartas):
        """Agrupa cartas por palo"""
        grupos = {}
        for carta in cartas:
            if carta.palo not in grupos:
                grupos[carta.palo] = []
            grupos[carta.palo].append(carta)
        return grupos

    @staticmethod
    def agrupar_por_valor(cartas):
        """Agrupa cartas por valor"""
        grupos = {}
        for carta in cartas:
            if carta.valor not in grupos:
                grupos[carta.valor] = []
            grupos[carta.valor].append(carta)
        return grupos

    @staticmethod
    def contar_por_palo(cartas):
        """Cuenta cartas por palo"""
        conteos = {}
        for carta in cartas:
            conteos[carta.palo] = conteos.get(carta.palo, 0) + 1
        return conteos

    @staticmethod
    def contar_por_valor(cartas):
        """Cuenta cartas por valor"""
        conteos = {}
        for carta in cartas:
            conteos[carta.valor] = conteos.get(carta.valor, 0) + 1
        return conteos

    @staticmethod
    def buscar_secuencias(cartas):
        """Busca secuencias consecutivas en las cartas"""
        if not cartas:
            return []

        # Ordenar cartas por valor
        cartas_ordenadas = OrdenadorCartas.ordenar_por_rank(cartas)
        secuencias = []
        secuencia_actual = [cartas_ordenadas[0]]

        for i in range(1, len(cartas_ordenadas)):
            carta_anterior = cartas_ordenadas[i-1]
            carta_actual = cartas_ordenadas[i]

            valor_anterior = OrdenadorCartas.get_valor_numerico(carta_anterior)
            valor_actual = OrdenadorCartas.get_valor_numerico(carta_actual)

            # Si es consecutiva (valor anterior - 1 = valor actual)
            if valor_anterior - 1 == valor_actual:
                secuencia_actual.append(carta_actual)
            else:
                # Termina la secuencia actual si tiene más de 1 carta
                if len(secuencia_actual) > 1:
                    secuencias.append(secuencia_actual)
                secuencia_actual = [carta_actual]

        # Agregar la última secuencia si es válida
        if len(secuencia_actual) > 1:
            secuencias.append(secuencia_actual)

        return secuencias
