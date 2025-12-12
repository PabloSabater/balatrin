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
        recompensa = 10 + ante * 2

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
        recompensa = 15 + ante * 3

        super().__init__(
            nombre=f"Big Blind",
            descripcion="Ciega grande con objetivo más alto",
            objetivo_score=objetivo_score,
            recompensa_dinero=recompensa
        )
        self.ante = ante

class BossBlind(Blind):
    """Boss Blind - Objetivos altos (sin efectos especiales por ahora)"""

    def __init__(self, ante, objetivo_base=600):
        # Calcular objetivo basado en el ante (el más alto)
        objetivo_score = objetivo_base + (ante - 1) * 100
        recompensa = 25 + ante * 5

        super().__init__(
            nombre=f"Boss Blind",
            descripcion="Ciega jefe con el objetivo más alto",
            objetivo_score=objetivo_score,
            recompensa_dinero=recompensa
        )
        self.ante = ante

class GestorBlinds:
    """Gestiona la progresión de blinds y antes"""

    def __init__(self, ante_inicial=1):
        self.ante_actual = ante_inicial
        self.blind_index = 0  # 0: Small, 1: Big, 2: Boss
        self.blind_actual = None
        self.dinero_total = 0

        # Crear el primer blind
        self.avanzar_a_siguiente_blind()

    def avanzar_a_siguiente_blind(self):
        """Avanza al siguiente blind en la secuencia"""
        if self.blind_index == 0:
            # Small Blind
            self.blind_actual = SmallBlind(self.ante_actual)
        elif self.blind_index == 1:
            # Big Blind
            self.blind_actual = BigBlind(self.ante_actual)
        elif self.blind_index == 2:
            # Boss Blind
            self.blind_actual = BossBlind(self.ante_actual)

        return self.blind_actual

    def completar_blind_actual(self):
        """Marca el blind actual como completado y da recompensa"""
        if self.blind_actual:
            self.blind_actual.completado = True
            self.dinero_total += self.blind_actual.recompensa_dinero

            # Avanzar al siguiente blind
            self.blind_index += 1

            if self.blind_index > 2:
                # Completó Boss Blind, avanzar al siguiente ante
                self.ante_actual += 1
                self.blind_index = 0

            # Crear el siguiente blind
            self.avanzar_a_siguiente_blind()
            return True
        return False

    def get_progreso_ante(self):
        """Retorna el progreso en el ante actual (0-2)"""
        return self.blind_index

    def get_info_progreso(self):
        """Retorna información del progreso actual"""
        tipos_blind = ["Small", "Big", "Boss"]
        blind_actual_tipo = tipos_blind[self.blind_index]

        return {
            'ante': self.ante_actual,
            'blind_tipo': blind_actual_tipo,
            'blind_numero': self.blind_index + 1,
            'total_blinds_ante': 3,
            'dinero': self.dinero_total
        }

    def reiniciar(self):
        """Reinicia el sistema de blinds"""
        self.ante_actual = 1
        self.blind_index = 0
        self.dinero_total = 0
        self.avanzar_a_siguiente_blind()
