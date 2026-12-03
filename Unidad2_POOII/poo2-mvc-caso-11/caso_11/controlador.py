class ControladorBancoAlimentos:
    def __init__(self, modelo, vista):
        self.modelo = modelo
        self.vista = vista

        if getattr(self.vista, "btn_guardar", None) is not None:
            self.vista.btn_guardar.clicked.connect(self.registrar_alimento)
        if getattr(self.vista, "btn_entregar", None) is not None:
            self.vista.btn_entregar.clicked.connect(self.registrar_entrega)
        if getattr(self.vista, "btn_limpiar", None) is not None:
            self.vista.btn_limpiar.clicked.connect(self.limpiar_campos)

        if getattr(self.vista, "btn_eliminar", None) is not None:
            self.vista.btn_eliminar.clicked.connect(self.anular_entrega_seleccionada)
        if getattr(self.vista, "btn_anular", None) is not None:
            self.vista.btn_anular.clicked.connect(self.anular_entrega_seleccionada)
        if getattr(self.vista, "btn_buscar", None) is not None:
            self.vista.btn_buscar.clicked.connect(self.buscar_alimentos)
        if getattr(self.vista, "btn_reporte", None) is not None:
            self.vista.btn_reporte.clicked.connect(self.ver_reporte)

        self.refrescar_todo("Sistema listo")

    def refrescar_todo(self, estado="Listo"):
        self.vista.mostrar_alimentos(self.modelo.alimentos)
        if hasattr(self.vista, "mostrar_entregas"):
            self.vista.mostrar_entregas(self.modelo.entregas)
        if hasattr(self.vista, "mostrar_estado"):
            rep = self.modelo.reporte()
            self.vista.mostrar_estado(
                f"{estado} · Alimentos: {rep['alimentos']} · "
                f"Unidades: {rep['unidades']} · Entregas activas: {rep['activas']}"
            )

    def limpiar_campos(self):
        self.vista.limpiar()
        self.refrescar_todo("Campos limpiados")

    def registrar_alimento(self):
        try:
            nombre, peso, stock = self.vista.pedir_datos_alimento()
            codigo, error = self.modelo.registrar(nombre, float(peso), int(stock))
            if error is not None:
                self.vista.mostrar_error(error)
                return

            self.modelo.guardar()
            self.vista.limpiar()
            self.refrescar_todo(f"Alimento registrado (código {codigo})")
            self.vista.mostrar_mensaje(f"Alimento registrado con el código {codigo}.")
        except ValueError:
            self.vista.mostrar_error("Ingrese valores numéricos válidos en peso y stock.")

    def registrar_entrega(self):
        try:
            codigo, cantidad, familia, fecha = self.vista.pedir_datos_entrega()
            entrega, quedan, error = self.modelo.entregar(int(codigo), int(cantidad), familia, fecha)
            if error is not None:
                self.vista.mostrar_error(error)
                return

            self.modelo.guardar()
            self.refrescar_todo(f"Entrega N.º {entrega.numero} registrada")
            self.vista.mostrar_mensaje(
                f"Entrega N.º {entrega.numero}: {entrega.kg_entregados:.2f} kg. "
                f"Quedan {quedan} unidades."
            )
        except ValueError:
            self.vista.mostrar_error("Ingrese valores numéricos válidos en código y cantidad.")

    def anular_entrega_seleccionada(self):
        numero = self.vista.obtener_numero_entrega_seleccionada()
        if numero is None:
            self.vista.mostrar_error("Seleccione una entrega en la tabla para anular.")
            return

        entrega, error = self.modelo.anular(numero)
        if error is not None:
            self.vista.mostrar_error(error)
            return

        self.modelo.guardar()
        self.refrescar_todo(f"Entrega N.º {numero} anulada")
        self.vista.mostrar_mensaje(
            f"Entrega N.º {numero} anulada. Vuelven {entrega.cantidad} "
            f"unidades al código {entrega.codigo_alimento}."
        )

    def buscar_alimentos(self):
        texto = self.vista.pedir_nombre_busqueda()
        if texto.strip() == "":
            self.vista.mostrar_alimentos(self.modelo.alimentos)
            return
        resultados = self.modelo.buscar(texto)
        if len(resultados) == 0:
            self.vista.mostrar_error("No se encontraron alimentos con ese nombre.")
        else:
            self.vista.mostrar_alimentos(resultados)

    def ver_reporte(self):
        rep = self.modelo.reporte()
        bajos_texto = ", ".join(f"{a.nombre} ({a.stock})" for a in rep["bajos"]) or "Ninguno"
        self.vista.mostrar_mensaje(
            f"Total de alimentos: {rep['alimentos']}\n"
            f"Unidades en stock: {rep['unidades']}\n"
            f"Entregas activas: {rep['activas']}\n"
            f"Entregas anuladas: {rep['anuladas']}\n"
            f"Total kg entregados: {rep['total_kg']:.2f} kg\n"
            f"Stock bajo (< 5): {bajos_texto}"
        )