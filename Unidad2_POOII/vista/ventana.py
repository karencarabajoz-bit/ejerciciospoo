import sys
from pathlib import Path
from PyQt6.QtWidgets import QApplication, QMainWindow, QMessageBox
from PyQt6.uic import loadUi

# Carpeta donde está este archivo .py (y el .ui, y el logo)
CARPETA = Path(__file__).parent


class VentanaPrincipal(QMainWindow):
    def __init__(self):
        super().__init__()
        # Ruta completa al .ui: funciona desde cualquier carpeta
        loadUi(str(CARPETA / "Ventana_Secundaria.ui"), self)
        # Señal → función: al hacer clic en GUARDAR se ejecuta mostrarMensaje
        self.pushButton_2.clicked.connect(self.mostrarMensaje)
    #para botones como enviar mensaje
    def mostrarMensaje(self):
        qmsg = QMessageBox()
        qmsg.setWindowTitle("Mensaje")
        qmsg.setText("¡Hola! Este es un mensaje de prueba.")
        qmsg.exec()



app = QApplication(sys.argv)
ventana_principal = VentanaPrincipal()
ventana_principal.show()
sys.exit(app.exec())
