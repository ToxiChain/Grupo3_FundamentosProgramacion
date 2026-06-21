# Diseño del Sistema — Delicias del Mundo

## Diagrama de flujo
Ver imagen en el informe técnico (sección 1.3) — elaborado en PSeInt.

## Pseudocódigo
Ver sección 1.4 del informe técnico — elaborado en PSeInt (.psc).

## Arquitectura modular

```
main.py
  └── importa database.py     (listas, constantes, CSV)
  └── importa exportaciones.py (operaciones del menú)
        └── importa database.py
        └── importa validaciones.py (funciones de validación)
```

## Archivos generados en ejecución

- `data/inventario.csv` — estado actual del inventario
- `data/historial_ventas.csv` — registro de todas las ventas
- `data/historial_reposiciones.csv` — registro de todas las reposiciones
