from controlador import ControladorBancoAlimentos
from modelo import BancoAlimentos
from vista import VistaBancoAlimentos

modelo = BancoAlimentos()
vista = VistaBancoAlimentos()
controlador = ControladorBancoAlimentos(modelo, vista)

controlador.ejecutar()