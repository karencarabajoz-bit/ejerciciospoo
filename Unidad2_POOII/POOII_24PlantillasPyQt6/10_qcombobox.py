# Ejemplo 10 · QComboBox: lista desplegable   (diapositiva 14)
# POO II · Unidad 2 · 2.4 Componentes y layouts de PyQt6 · TEC Azuay
# Escriba SOLO en el espacio marcado. Lo demás ya está listo.

import sys
from PyQt6.QtWidgets import (QApplication, QMainWindow, QWidget, QComboBox,
                             QLabel, QVBoxLayout)

app = QApplication(sys.argv)
ventana = QMainWindow()
ventana.setWindowTitle("QComboBox")
contenedor = QWidget()
columna = QVBoxLayout()

# ================= ESCRIBA AQUÍ ==================
# 1. Cree cmb_tipo = QComboBox() con addItems(["Ahorros", "Corriente"])
# 2. Cree lbl = QLabel("Seleccionó: Ahorros")
# 3. Función cambio(): usa cmb_tipo.currentText()
# 4. Conecte: cmb_tipo.currentIndexChanged.connect(cambio)
# 5. Agregue cmb_tipo y lbl a la columna





# ================================================

contenedor.setLayout(columna)
ventana.setCentralWidget(contenedor)
ventana.show()
sys.exit(app.exec())
