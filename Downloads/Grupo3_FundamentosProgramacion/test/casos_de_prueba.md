# Casos de Prueba — Delicias del Mundo

| CP | Tipo | Función | Entrada | Resultado esperado | Estado |
|----|------|---------|---------|-------------------|--------|
| CP-01 | Normal | registrar_producto() | Código: PRD01, Nombre: Chocolate Sublime, País: Peru, Cat: 1, Stock: 20, Precio: 2.50, Vence: 31/12/2027 | Producto registrado. Umbral auto: 10. Guardado en inventario.csv | PASÓ |
| CP-02 | Normal | consultar_stock() | Código: JET01 (stock=48, umbral=10) | Muestra datos completos y estado stock: OK | PASÓ |
| CP-03 | Normal | alertar_vencimientos() | BBB02 con 15 días para vencer; LOT03 vencido | BBB02 en PRÓXIMOS ordenado; LOT03 en VENCIDOS | PASÓ |
| CP-04 | Normal | registrar_venta() | Código: JET01, Cantidad: 5 | Stock pasa de 48 a 43. Muestra precio compra, venta y margen. Guardado en historial_ventas.csv | PASÓ |
| CP-05 | Normal | reponer_stock() | Código: BBB02, Cantidad: 15, Precio: 0.45, Proveedor: Dist. Lima, Fecha: 30/06/2027 | Stock pasa de 8 a 23. Fecha actualizada. Guardado en historial_reposiciones.csv | PASÓ |
| CP-06 | Normal | generar_reporte() | Filtro: 1 (todos) | Reporte con 5 productos y resumen de totales | PASÓ |
| CP-07 | Inválido | registrar_producto() | Código: PR@01 (carácter especial @) | [ERROR] El código solo puede contener letras y números. Pide reingreso. | PASÓ |
| CP-08 | Inválido | registrar_venta() | Cantidad: 100 (mayor que stock de 43) | [ERROR] Stock insuficiente. Máximo: 43 unidades. Pide reingreso. | PASÓ |
| CP-L1 | Límite | validar_fecha() | Fecha: 31/12/ANIO_MAX (año actual + 10) | Sistema acepta la fecha por estar dentro del rango máximo permitido | PASÓ |
| CP-L2 | Límite | registrar_venta() | Producto con vencimiento = hoy (días = 0) | Advertencia "vence HOY", pide confirmación (s/n) antes de proceder | PASÓ |
