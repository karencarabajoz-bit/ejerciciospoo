# Ejemplo 05 · Layouts anidados   (diapositiva 9)
# POO II · Unidad 2 · 2.4 Componentes y layouts de PyQt6 · TEC Azuay
# Escriba SOLO en el espacio marcado. Lo demás ya está listo.

import sys
from PyQt6.QtWidgets import (QApplication, QMainWindow, QWidget, QLabel,
                             QVBoxLayout, QHBoxLayout)

app = QApplication(sys.argv)
ventana = QMainWindow()
ventana.setWindowTitle("Layouts anidados")
contenedor = QWidget()

# ================= ESCRIBA AQUÍ ==================
# 1. Cree columna = QVBoxLayout() y agregue el QLabel "TÍTULO"
# 2. Cree fila = QHBoxLayout() con "Opción A" y "Opción B"
# 3. Meta la fila en la columna con addLayout
# 4. Agregue a la columna el QLabel "Pie de página"





# ================================================

contenedor.setLayout(columna)
ventana.setCentralWidget(contenedor)
ventana.show()
sys.exit(app.exec())
