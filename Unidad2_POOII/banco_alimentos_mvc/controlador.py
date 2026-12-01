class ControladorBancoAlimentos:
    def __init__(self, modelo, vista):
        self.modelo = modelo
        self.vista = vista

    def ejecutar(self):
        opcion = ""
        while opcion != "8":
            opcion = self.vista.mostrar_menu()

            if opcion == "1":
                try:
                    nombre, peso, stock = self.vista.pedir_datos_alimento()
                    codigo, error = self.modelo.registrar(nombre, float(peso), int(stock))
                    if error is not None:
                        self.vista.mostrar_error(error)
                    else:
                        self.vista.mostrar_mensaje(f"Alimento registrado con el código {codigo}.")
                except ValueError:
                    self.vista.mostrar_error("ingrese valores numéricos válidos.")

            elif opcion == "2":
                self.vista.mostrar_alimentos(self.modelo.alimentos)

            elif opcion == "3":
                try:
                    codigo, cantidad, familia = self.vista.pedir_datos_entrega()
                    entrega, quedan, error = self.modelo.entregar(int(codigo), int(cantidad), familia)
                    if error is not None:
                        self.vista.mostrar_error(error)
                    else:
                        self.vista.mostrar_mensaje(
                            f"Entrega N.º {entrega.numero}: {entrega.kg_entregados:.2f} kg. "
                            f"Quedan {quedan} unidades."
                        )
                except ValueError:
                    self.vista.mostrar_error("ingrese valores numéricos válidos.")

            elif opcion == "4":
                texto = self.vista.pedir_nombre_busqueda()
                resultados = self.modelo.buscar(texto)
                if len(resultados) == 0:
                    self.vista.mostrar_error("no se encontraron alimentos con ese nombre")
                else:
                    self.vista.mostrar_alimentos(resultados)

            elif opcion == "5":
                try:
                    numero = int(self.vista.pedir_numero_entrega())
                    entrega, error = self.modelo.anular(numero)
                    if error is not None:
                        self.vista.mostrar_error(error)
                    else:
                        self.vista.mostrar_mensaje(
                            f"Entrega N.º {numero} anulada. Vuelven {entrega.cantidad} "
                            f"unidades al código {entrega.codigo_alimento}."
                        )
                except ValueError:
                    self.vista.mostrar_error("ingrese un número válido.")

            elif opcion == "6":
                self.vista.mostrar_entregas(self.modelo.entregas)

            elif opcion == "7":
                self.vista.mostrar_reporte(self.modelo.reporte())

            elif opcion == "8":
                self.modelo.guardar()
                self.vista.mostrar_mensaje("Datos guardados. ¡Hasta pronto!")

            else:
                self.vista.mostrar_error("opción no válida")