# POO II · Guía Práctica 2 · Patrón MVC con Qt Designer

**Pareja N.º 11 · Caso 11: Banco de alimentos parroquial**

TEC Azuay · POO II · Período 2026-2P

## Integrantes

| Nombre | Usuario de GitHub |
|--------|-------------------|
| Karen Carabajo | @karencarabajoz-bit |
| Domenica Crespo | @domenicacrespoest-gif |

## Contenido del repositorio

```
.
├── README.md
├── Capturas/              Capturas de las pruebasP
└── caso_11/               Caso 11: Banco de alimentos parroquial
    ├── main.py
    ├── modelo.py          Modelo
    ├── vista.py           Vista
    ├── controlador.py     Controlador
    ├── ventana_banco.ui   Ventana de Qt Designer
    ├── estilos.qss        Estilos
    ├── logo.png
    ├── alimentos.txt      Datos de los alimentos
    └── entregas.txt       Datos de las entregas
```

## Cómo ejecutar

Requisitos: Python 3.12 o 3.13 y PyQt6.

```
pip install PyQt6
cd caso_11
python main.py
```

El programa guarda `alimentos.txt` y `entregas.txt` en la misma carpeta del código. Los datos se guardan después de cada registro, entrega o anulación. Al abrir el programa se vuelven a leer.

Si `alimentos.txt` no existe, se crean 3 alimentos iniciales (Arroz, Atún y Aceite). En ese caso también se reinicia `entregas.txt`.

## Caso 11: Banco de alimentos parroquial

Sistema para registrar alimentos donados y las entregas a familias, separado en Modelo, Vista y Controlador.

| Capa | Archivo | Responsabilidad |
|------|---------|-----------------|
| Modelo | `modelo.py` (clases `Alimento`, `Entrega` y `BancoAlimentos`) | Datos, reglas (`ValueError`), búsqueda, reporte y archivos `.txt` |
| Vista | `vista.py` y `ventana_banco.ui` | Ventana de Qt Designer: lee lo escrito y muestra tablas, reporte y mensajes |
| Controlador | `controlador.py` (clase `ControladorBancoAlimentos`) | Conecta los botones con el modelo y le dice a la vista qué mostrar |

**Reglas que valida el modelo:** nombre del alimento obligatorio y sin comas, peso por unidad mayor que 0, stock no negativo, código de alimento existente, cantidad mayor que 0, unidades suficientes en stock, máximo 5 unidades por entrega, apellido de la familia obligatorio y sin comas, y anular solo entregas activas (las unidades vuelven al stock).

En lugar de dinero se calculan los **kg entregados** = cantidad × peso por unidad.

### Datos iniciales (si el archivo no existe)

| Código | Alimento | Peso por unidad (kg) | Stock |
|--------|----------|----------------------|-------|
| 1 | Arroz (funda) | 2.00 | 50 |
| 2 | Atún (lata) | 0.18 | 80 |
| 3 | Aceite (litro) | 0.92 | 30 |

## Opciones de la guía en la ventana

| Opción | Dónde está |
|--------|------------|
| 1. Registrar alimento | Campos Alimento, Peso por unidad y Stock inicial, botón «Guardar alimento» |
| 2. Mostrar alimentos | Tabla «Alimentos disponibles» |
| 3. Entregar a una familia | Seleccionar un alimento en la tabla, llenar Familia, Cantidad y Fecha, y pulsar «Entregar» |
| 4. Buscar por nombre | Tabla de alimentos |
| 5. Anular entrega | Seleccionar una fila en «Entregas realizadas» y pulsar «Anular entrega seleccionada» |
| 6. Mostrar entregas | Tabla «Entregas realizadas» |
| 7. Reporte general | Botón «Ver reporte» |
| 8. Salir (guarda los archivos) | Cerrar la ventana |

## Pruebas realizadas

### Ventana inicial

| Prueba | Resultado esperado | Captura |
|--------|--------------------|---------|
| Abrir el programa | Se ve la ventana «Banco de alimentos» con los alimentos iniciales y la tabla de entregas vacía | ![inicio](Capturas/inicio.png) |

### Registrar alimentos

| Prueba | Resultado esperado | Captura |
|--------|--------------------|---------|
| Llenar el formulario: harina, peso 2.0 kg, stock 100, y pulsar «Guardar alimento» | El alimento se registra con el código 8 y aparece en la tabla de alimentos | ![registrar](Capturas/registrar.png) |

### Entregar y anular

| Prueba | Resultado esperado | Captura |
|--------|--------------------|---------|
| Seleccionar harina (código 8) en la tabla y llenar: familia Crespo, cantidad 3, fecha 2026-12-04 | Datos listos para entregar sobre el alimento seleccionado | ![entregar datos](Capturas/entregar_datos.png) |
| Pulsar «Entregar» | Mensaje «Entrega N.º 1: 6.00 kg. Quedan 97 unidades.» | ![entregar](Capturas/entregar.png) |
| Seleccionar la entrega 1 y pulsar «Anular entrega seleccionada» | Pregunta «¿Anular la entrega N.º 1? El stock volverá al inventario.» | ![anular](Capturas/anular.png) |

### Reporte

| Prueba | Resultado esperado | Captura |
|--------|--------------------|---------|
| Pulsar «Ver reporte» después de la primera entrega | 8 alimentos, 272 unidades en stock, 1 entrega activa, 0 anuladas, 6.00 kg entregados y los alimentos con stock bajo (menos de 5 unidades): papa (2), ty (4), papa (4) | ![reporte](Capturas/reporte.png) |

## Validaciones

| Prueba | Resultado esperado |
|--------|--------------------|
| Registrar un alimento con el nombre vacío | Error: el nombre es obligatorio |
| Entregar con un alimento que no existe | Error: no existe ese código |
| Entregar 6 unidades | Error: máximo 5 unidades por entrega |
| Entregar 0 unidades | Error: la cantidad debe ser mayor a cero |
| Entregar más unidades de las que hay en stock | Error: no hay unidades suficientes |
| Anular otra vez una entrega anulada | Error: la entrega N ya está anulada |

## Qué hizo cada integrante

| Integrante | Aporte |
|------------|--------|
| Karen Carabajo | Realizó los modelos de los dos casos junto con el MVC, y la interfaz en Qt Designer |
| Domenica Crespo | Realizó arreglos en la parte gráfica de Qt Designer, arreglos de validaciones en los dos casos, y el README con la estructura, las instrucciones de ejecución y las evidencias de trabajo |
