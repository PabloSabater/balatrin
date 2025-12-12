.PHONY: help test debug play clean install

# Comandos principales
help:
	@echo "Comandos disponibles:"
	@echo "  make install     - Instalar dependencias necesarias"
	@echo "  make play        - Ejecutar el juego principal"
	@echo "  make test        - Ejecutar la interfaz de prueba del sistema de poker"
	@echo "  make debug       - Ejecutar el sistema de debug con manos específicas"
	@echo "  make clean       - Limpiar archivos temporales"

# Instalar dependencias
install:
	@echo "Instalando dependencias de Python..."
	python3 -m pip install --upgrade pip
	python3 -m pip install -r requirements.txt
	@echo "Dependencias instaladas correctamente!"

# Ejecutar el juego principal
play:
	python3 balatro_game.py

# Ejecutar la interfaz de prueba
test:
	python3 balatro_test.py

# Ejecutar el sistema de debug
debug:
	python3 poker_debug.py

# Limpiar archivos temporales
clean:
	find . -name "*.pyc" -delete
	find . -name "__pycache__" -type d -exec rm -rf {} +
