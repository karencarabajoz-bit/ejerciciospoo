import sys
from pathlib import Path

from PyQt6.QtWidgets import QApplication

from modelo import BancoAlimentos
from vista import VistaBancoAlimentos
from controlador import ControladorBancoAlimentos


CARPETA = Path(__file__).resolve().parent

app = QApplication(sys.argv)


app.setStyleSheet((CARPETA / "estilos.qss").read_text(encoding="utf-8"))


modelo = BancoAlimentos()                               
vista = VistaBancoAlimentos()                            

modelo = BancoAlimentos()          
vista = VistaBancoAlimentos()                           

controlador = ControladorBancoAlimentos(modelo, vista)   

vista.show()
sys.exit(app.exec())