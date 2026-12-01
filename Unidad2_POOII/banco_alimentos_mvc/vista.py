class VistaBancoAlimentos:
    def mostrar_menu(self):
        print("\n--- BANCO DE ALIMENTOS PARROQUIAL ---")
        print("1. Registrar alimento")
        print("2. Mostrar alimentos")
        print("3. Entregar a una familia")
        print("4. Buscar por nombre")
        print("5. Anular entrega")
        print("6. Mostrar entregas")
        print("7. Reporte general")
        print("8. Salir")
        return input("Elija una opción: ").strip()

    def pedir_datos_alimento(self):
        nombre = input("Nombre del alimento: ").strip()
        peso = input("Peso por unidad (kg): ").strip()
        stock = input("Stock: ").strip()
        return nombre, peso, stock

    def pedir_nombre_busqueda(self):
        return input("Ingrese el nombre a buscar: ").strip()

    def pedir_datos_entrega(self):
        codigo = input("Código del alimento: ").strip()
        cantidad = input("Cantidad: ").strip()
        familia = input("Apellido de la familia: ").strip()
        fecha = input("Fecha (sin comas): ").strip()
        return codigo, cantidad, familia

    def pedir_numero_entrega(self):
        return input("Número de la entrega: ").strip()

    def mostrar_alimentos(self, alimentos):
        if len(alimentos) == 0:
            print("No hay alimentos para mostrar.")
            return
        print(f"\n{'Código':<8}{'Nombre':<20}{'Peso (kg)':<12}{'Stock':<6}")
        print("-" * 46)
        for a in alimentos:
            print(f"{a.codigo:<8}{a.nombre:<20}{a.peso_unidad:<12.2f}{a.stock:<6}")

    def mostrar_entregas(self, entregas):
        if len(entregas) == 0:
            print("No hay entregas registradas.")
            return
        print(f"\n{'N.º':<5}{'Cód.':<6}{'Familia':<14}{'Cant.':<7}{'Kg':<8}{'Fecha':<10}{'Estado':<8}")
        print("-" * 62)
        for e in entregas:
            print(
                f"{e.numero:<5}{e.codigo_alimento:<6}{e.familia:<14}"
                f"{e.cantidad:<7}{e.kg_entregados:<8.2f}{e.fecha:<10}{e.estado:<8}"
            )

    def mostrar_reporte(self, d):
        print("\n=== REPORTE GENERAL ===")
        print(f"Alimentos registrados: {d['alimentos']}")
        print(f"Unidades en stock: {d['unidades']}")
        print(f"Entregas activas: {d['activas']}")
        print(f"Entregas anuladas: {d['anuladas']}")
        print(f"Total de kg entregados: {d['total_kg']:.2f}")
        print("Alimentos con menos de 5 unidades:")
        if len(d["bajos"]) == 0:
            print("  Ninguno")
        else:
            for a in d["bajos"]:
                print(f"  - {a.nombre} ({a.stock} unidades)")

    def mostrar_mensaje(self, mensaje):
        print(mensaje)

    def mostrar_error(self, mensaje):
        print(f"Error: {mensaje}")