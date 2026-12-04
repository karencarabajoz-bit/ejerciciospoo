class ControladorBancoAlimentos:
    
    def __init__(self, modelo, vista):
        self.modelo = modelo
        self.vista = vista

        
        self.vista.btn_guardar.clicked.connect(self.guardar_alimento)
        self.vista.btn_limpiar.clicked.connect(self.vista.limpiar)
        self.vista.btn_entregar.clicked.connect(self.entregar)
        self.vista.btn_anular.clicked.connect(self.anular)
        self.vista.btn_reporte.clicked.connect(self.ver_reporte)

        self.refrescar("Sistema listo")

    def refrescar(self, mensaje):
        
        self.vista.mostrar_alimentos(self.modelo.alimentos)
        self.vista.mostrar_entregas(self.modelo.entregas)
        r = self.modelo.reporte()
        self.vista.mostrar_estado(
            f"{mensaje} · Alimentos: {r['alimentos']} · Unidades: {r['unidades']}"
            f" · Entregas activas: {r['activas']}"
        )

    def guardar_alimento(self):
        nombre, peso, stock = self.vista.datos_alimento()

        
        try:
            peso = float(peso.replace(",", "."))  # acepta 0,18 y 0.18
            stock = int(stock)
        except ValueError:
            self.vista.mostrar_error("El peso y el stock deben ser números válidos.")
            return

        
        codigo, error = self.modelo.registrar(nombre, peso, stock)
        if error is not None:
            self.vista.mostrar_error(error.capitalize() + ".")
            return

        self.vista.limpiar()
        self.refrescar(f"Alimento registrado (código {codigo})")

    def entregar(self):
       
        codigo = self.vista.codigo_seleccionado()
        if codigo is None:
            self.vista.mostrar_error("Seleccione un alimento en la tabla.")
            return

        familia, cantidad, fecha = self.vista.datos_entrega()
        try:
            cantidad = int(cantidad)
        except ValueError:
            self.vista.mostrar_error("La cantidad debe ser un número entero.")
            return

        entrega, quedan, error = self.modelo.entregar(codigo, cantidad, familia, fecha)
        if error is not None:
            self.vista.mostrar_error(error.capitalize() + ".")
            return

        self.vista.limpiar_entrega()
        self.refrescar(f"Entrega N.º {entrega.numero} registrada")
        self.vista.mostrar_mensaje(
            f"Entrega N.º {entrega.numero}: {entrega.kg_entregados:.2f} kg. Quedan {quedan} unidades."
        )

    def anular(self):
        numero = self.vista.numero_entrega_seleccionada()
        if numero is None:
            self.vista.mostrar_error("Seleccione una entrega en la tabla de entregas.")
            return

      
        if not self.vista.confirmar(f"¿Anular la entrega N.º {numero}? El stock volverá al inventario."):
            return  # el usuario dijo No

        entrega, error = self.modelo.anular(numero)
        if error is not None:
            self.vista.mostrar_error(error.capitalize() + ".")
            return

        self.refrescar(f"Entrega N.º {numero} anulada")

    def ver_reporte(self):
        r = self.modelo.reporte()
        bajos = ", ".join(f"{a.nombre} ({a.stock})" for a in r["bajos"]) or "Ninguno"
        self.vista.mostrar_mensaje(
            f"Total de alimentos: {r['alimentos']}\n"
            f"Unidades en stock: {r['unidades']}\n"
            f"Entregas activas: {r['activas']}\n"
            f"Entregas anuladas: {r['anuladas']}\n"
            f"Total kg entregados: {r['total_kg']:.2f} kg\n"
            f"Stock bajo (< 5): {bajos}"
        )