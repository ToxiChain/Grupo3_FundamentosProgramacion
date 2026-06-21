# Requerimientos Funcionales — Delicias del Mundo

## RF-01: Registrar producto
El sistema permite ingresar nuevos productos con: código (letras+números, inicia con letra, 3–10 chars),
nombre (letras, números y símbolos permitidos), país de origen, categoría (Chocolates/Caramelos/Snacks),
stock inicial (mayor a 12), precio de compra (mayor a 0, menor a S/10,000) y fecha de vencimiento
(DD/MM/AAAA, futura, año máximo = año actual + 10). El umbral se asigna automáticamente (UMBRAL_FIJO=10).

## RF-02: Consultar stock
Busca un producto por código. Primero valida el formato del código (diferencia "código inválido" de
"no encontrado"). Muestra precio de compra, precio de venta con margen 35%, días para vencer y
alerta si el stock está bajo el umbral mínimo.

## RF-03: Alertas de vencimiento
Clasifica todos los productos en VENCIDO (días < 0), PRÓXIMO A VENCER (0 ≤ días ≤ 30) u OK.
Los ordena por urgencia. Detecta productos que vencen hoy específicamente.

## RF-04: Registrar venta
Bloquea la venta si el producto está vencido. Si vence pronto (≤ 30 días) muestra advertencia
y pide confirmación. Descuenta stock, calcula precio de venta con margen, registra en
historial_ventas.csv automáticamente.

## RF-05: Generar reporte
Muestra el inventario con 6 filtros: todos, por categoría, stock bajo, vencidos, próximos a vencer
y por país. Incluye resumen con total de unidades, valor total de compra, conteo de alertas.

## RF-06: Guardar en archivo CSV
Persiste los datos en inventario.csv. Se guarda automáticamente después de registrar, vender
y reponer. También al salir por opción 7.

## RF-07: Validar entradas
Valida código (sin caracteres especiales, inicia con letra, tiene letras Y números), nombre y país
(mínimo 3 y 2 caracteres respectivamente), stock (mayor a 12, menor a 10,000), precio (mayor a 0,
finito, menor a S/10,000), fecha (formato DD/MM/AAAA, real en calendario, futura, año realista).
En caso de error muestra mensaje específico y pide reingreso sin cerrar el programa.

## RF-08: Reponer stock
Registra la reposición con: cantidad (mayor a 0), precio unitario del nuevo lote, proveedor,
y nueva fecha de vencimiento. Actualiza el precio y la fecha de vencimiento en el inventario.
Guarda en historial_reposiciones.csv automáticamente.
