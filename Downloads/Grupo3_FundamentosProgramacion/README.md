# Sistema de Gestión de Inventario — Delicias del Mundo

## Descripción del proyecto

Este proyecto fue desarrollado como parte del curso **Fundamentos de Programación (CIIN1205P)**
de la Universidad Privada del Norte — Sede Cajamarca, ciclo 2026-I.

El sistema automatiza la gestión de inventario de la tienda de golosinas importadas
**"Delicias del Mundo"**, ubicada en el Jr. Del Comercio N° 412, Mercado Central de Cajamarca,
administrada por el Sr. Roberto Sánchez Chávarri.

### Problemas que resuelve

| # | Problema | Impacto estimado |
|---|----------|-----------------|
| 1 | Gestión manual de inventario en cuadernos físicos: genera desabastecimiento y sobrestock | S/ 300–600/mes en pérdidas |
| 2 | Falta de registro de fechas de vencimiento de productos importados (etiquetas en idioma extranjero) | S/ 150–400/mes en merma |

---

## Integrantes del Grupo 3

| Nombre | Módulo desarrollado |
|--------|-------------------|
| Cabellos Torres, Yajaira | validaciones.py |
| Carrera Rojas, Andersson | exportaciones.py (consultar, reporte) |
| Martos Asencio, Piero | database.py |
| Mendoza Cotrina, Rodrigo | exportaciones.py (venta, reposición) |
| Portal Silva, Gabriel | main.py + exportaciones.py (alertas, registro) |

---

## Estructura del proyecto

```
Grupo3_FundamentosProgramacion/
├── src/                          # Código fuente principal
│   ├── main.py                   # Punto de entrada — menú principal
│   ├── database.py               # Listas paralelas, constantes, CSV e historial
│   ├── validaciones.py           # Funciones de validación de entradas
│   └── exportaciones.py         # Funciones de cada opción del menú
│
├── data/                         # Archivos de datos generados por el sistema
│   ├── inventario.csv            # Inventario actual (se genera al ejecutar)
│   ├── historial_ventas.csv      # Registro de ventas (se genera al vender)
│   └── historial_reposiciones.csv # Registro de reposiciones
│
├── test/                         # Pruebas del programa
│   └── casos_de_prueba.md        # Documentación de los 10 casos de prueba
│
├── docs/                         # Documentación del proyecto
│   ├── requerimientos.md         # Requerimientos funcionales RF-01 a RF-08
│   └── diseño.md                 # Diagrama de flujo y pseudocódigo
│
└── README.md                     # Este archivo — descripción general
```


## Opciones del menú

| Opción | Función | Módulo |
|--------|---------|--------|
| 1 | Registrar producto | exportaciones.py |
| 2 | Consultar stock de un producto | exportaciones.py |
| 3 | Alertas de vencimiento (ordenadas por urgencia) | exportaciones.py |
| 4 | Registrar venta (bloquea vencidos, advierte próximos) | exportaciones.py |
| 5 | Reponer stock (registra proveedor y nuevo vencimiento) | exportaciones.py |
| 6 | Reporte completo con filtros y resumen | exportaciones.py |
| 7 | Guardar y salir | database.py |

---

## Constantes del sistema

| Constante | Valor | Descripción |
|-----------|-------|-------------|
| MAX_PRODUCTOS | 50 | Límite máximo de productos en el inventario |
| DIAS_ALERTA | 30 | Días de anticipación para alertar vencimiento |
| UMBRAL_FIJO | 10 | Umbral mínimo de stock igual para todos |
| STOCK_MINIMO | 12 | Stock inicial mínimo al registrar un producto |
| MARGEN_VENTA | 0.35 | Margen de ganancia del 35% sobre precio de compra |

---

## Tecnologías utilizadas

- **Lenguaje:** Python 3
- **Librerías:** `csv`, `os`, `datetime`, `math` (todas incluidas en Python)
- **Persistencia:** archivos CSV
- **Control de versiones:** Git / GitHub

---

*Curso: Fundamentos de Programación — CIIN1205P | UPN Cajamarca | Ciclo 2026-I*
