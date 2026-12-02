# Ejemplo 02 · QLabel: mostrar texto   (diapositiva 6)
# POO II · Unidad 2 · 2.4 Componentes y layouts de PyQt6 · TEC Azuay
# Escriba SOLO en el espacio marcado. Lo demás ya está listo.

import sys
from PyQt6.QtWidgets import (QApplication, QMainWindow, QLabel)

app = QApplication(sys.argv)
ventana = QMainWindow()
ventana.setWindowTitle("QLabel")

# ================= ESCRIBA AQUÍ ==================
# 1. Cree un QLabel con el texto "Hola, socios de la cooperativa"
# 2. Póngalo en el centro con setCentralWidget
# 3. Tamaño de la ventana: 400 x 150
lbl=QLabel("Hola, socios de la cooperativa")
ventana.setCentralWidget(lbl)
ventana.resize(400, 150)

# ================================================

ventana.show()
sys.exit(app.exec())
