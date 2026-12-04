from pathlib import Path

from PyQt6.uic import loadUi
from PyQt6.QtGui import QPixmap
from PyQt6.QtWidgets import QMainWindow, QTableWidgetItem, QMessageBox, QHeaderView

CARPETA = Path(__file__).resolve().parent


class VistaBancoAlimentos(QMainWindow):
    """La vista SOLO muestra y lee datos. Las reglas (validaciones) están en el modelo."""

    def __init__(self):
        super().__init__()
        
        loadUi(str(CARPETA / "ventana_alimentos.ui"), self)

        self.lbl_logo.setPixmap(QPixmap(str(CARPETA / "logo.png")))

    
        for tabla in (self.tabla, self.tabla_entregas):
            tabla.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)

   
    def datos_alimento(self):
        return self.txt_nombre.text(), self.txt_peso.text(), self.txt_stock.text()

    def datos_entrega(self):
        return self.txt_familia.text(), self.txt_cantidad.text(), self.txt_fecha.text()

    def codigo_seleccionado(self):
        
        fila = self.tabla.currentRow()
        if fila < 0:
            return None
        return int(self.tabla.item(fila, 0).text())  

    def numero_entrega_seleccionada(self):
       
        fila = self.tabla_entregas.currentRow()
        if fila < 0:
            return None
        return int(self.tabla_entregas.item(fila, 0).text())  

    
    def _llenar(self, tabla, filas):
        tabla.setRowCount(0)  
        for fila in filas:
            n = tabla.rowCount()
            tabla.insertRow(n)
            for col, texto in enumerate(fila):
                tabla.setItem(n, col, QTableWidgetItem(texto))

    def mostrar_alimentos(self, alimentos):
        self._llenar(self.tabla, [a.como_lista() for a in alimentos])

    def mostrar_entregas(self, entregas):
        self._llenar(self.tabla_entregas, [e.como_lista() for e in entregas])

    def limpiar(self):
        for caja in (self.txt_nombre, self.txt_peso, self.txt_stock):
            caja.clear()

    def limpiar_entrega(self):
        for caja in (self.txt_familia, self.txt_cantidad, self.txt_fecha):
            caja.clear()

    
    def mostrar_estado(self, texto, es_error=False):
        barra = self.statusBar()
        barra.setProperty("error", es_error)  
        barra.style().unpolish(barra)
        barra.style().polish(barra)
        barra.showMessage(texto)

    def mostrar_mensaje(self, mensaje):
        QMessageBox.information(self, "Banco de Alimentos", mensaje)

    def mostrar_error(self, mensaje):
        self.mostrar_estado(mensaje, es_error=True)  
        QMessageBox.warning(self, "Error", mensaje)  

    def confirmar(self, texto):
        
        respuesta = QMessageBox.question(
            self, "Confirmar anulación", texto,
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
            QMessageBox.StandardButton.No,  
        )
        return respuesta == QMessageBox.StandardButton.Yes