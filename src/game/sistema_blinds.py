"""
Sistema de blinds para Balatro
Maneja los diferentes tipos de blinds y su progresión de dificultad
"""

class Blind:
    """Clase base para todos los tipos de blinds"""

    def __init__(self, nombre, descripcion, objetivo_score, recompensa_dinero=0):
        self.nombre = nombre
        self.descripcion = descripcion
        self.objetivo_score = objetivo_score
        self.recompensa_dinero = recompensa_dinero
        self.completado = False

    def __str__(self):
        return f"{self.nombre}: {self.objetivo_score} puntos"

class SmallBlind(Blind):
    """Small Blind - Objetivos básicos"""

    def __init__(self, ante, objetivo_base=300):
        # Calcular objetivo basado en el ante
        objetivo_score = objetivo_base + (ante - 1) * 50
        recompensa = 3 + ante * 2

        super().__init__(
            nombre=f"Small Blind",
            descripcion="Ciega pequeña sin efectos especiales",
            objetivo_score=objetivo_score,
            recompensa_dinero=recompensa
        )
        self.ante = ante

class BigBlind(Blind):
    """Big Blind - Objetivos más altos"""

    def __init__(self, ante, objetivo_base=450):
        # Calcular objetivo basado en el ante (más alto que Small)
        objetivo_score = objetivo_base + (ante - 1) * 75
        recompensa = 5 + ante * 3

        super().__init__(
            nombre=f"Big Blind",
            descripcion="Ciega grande con objetivo más alto",
            objetivo_score=objetivo_score,
            recompensa_dinero=recompensa
        )
        self.ante = ante

class BossBlind(Blind):
    """Boss Blind - Objetivos muy altos con efectos especiales"""

    def __init__(self, ante, objetivo_base=600):
        # Calcular objetivo basado en el ante (el más alto)
        objetivo_score = objetivo_base + (ante - 1) * 100
        recompensa = 10 + ante * 5

        super().__init__(
            nombre=f"Boss Blind",
            descripcion="Ciega jefe con efectos especiales",
            objetivo_score=objetivo_score,
            recompensa_dinero=recompensa
        )
        self.ante = ante

class GestorBlinds:
    """Gestiona la progresión de blinds en el juego"""

    def __init__(self, ante_inicial=1):
        self.ante_actual = ante_inicial
        self.blind_actual = None
        self.indice_blind = 0  # 0: Small, 1: Big, 2: Boss
        self.dinero = 0

        # Inicializar con el primer blind
        self._generar_blind_actual()

    def _generar_blind_actual(self):
        """Genera el blind actual basado en el ante e índice"""
        if self.indice_blind == 0:
            self.blind_actual = SmallBlind(self.ante_actual)
        elif self.indice_blind == 1:
            self.blind_actual = BigBlind(self.ante_actual)
        else:  # indice_blind == 2
            self.blind_actual = BossBlind(self.ante_actual)

    def completar_blind_actual(self):
        """Marca el blind actual como completado y otorga recompensa"""
        if self.blind_actual and not self.blind_actual.completado:
            self.blind_actual.completado = True
            self.dinero += self.blind_actual.recompensa_dinero
            return True
        return False

    def aplicar_recompensas_completas(self, manos_no_gastadas):
        """
        Aplica todas las recompensas: blind + manos no gastadas + interés
        Retorna el dinero total después de aplicar las recompensas
        """
        if self.blind_actual and not self.blind_actual.completado:
            # Marcar como completado
            self.blind_actual.completado = True

            # Calcular recompensas
            recompensa_blind = self.blind_actual.recompensa_dinero
            recompensa_manos = manos_no_gastadas
            dinero_antes_interes = self.dinero + recompensa_blind + recompensa_manos
            interes = dinero_antes_interes // 5

            # Aplicar recompensas
            self.dinero = dinero_antes_interes + interes

            return self.dinero
        return self.dinero

    def siguiente_blind(self):
        """Avanza al siguiente blind"""
        self.indice_blind += 1
        
        if self.indice_blind > 2:  # Después del Boss Blind
            # Nuevo ante
            self.ante_actual += 1
            self.indice_blind = 0
        
        self._generar_blind_actual()

    def obtener_info_progreso(self):
        """Retorna información sobre el progreso actual"""
        tipos_blind = ["Small Blind", "Big Blind", "Boss Blind"]
        return {
            'ante': self.ante_actual,
            'tipo_blind': tipos_blind[self.indice_blind],
            'objetivo': self.blind_actual.objetivo_score,
            'recompensa': self.blind_actual.recompensa_dinero,
            'dinero_total': self.dinero
        }

    def resetear_progreso(self):
        """Resetea el progreso a los valores iniciales"""
        self.ante_actual = 1
        self.indice_blind = 0
        self.dinero = 0
        self._generar_blind_actual()
