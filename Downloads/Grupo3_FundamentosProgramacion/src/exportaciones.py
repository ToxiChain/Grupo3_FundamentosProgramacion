# =============================================================
# exportaciones.py
# Módulo de operaciones del sistema: todas las opciones del menú
# Curso: Fundamentos de Programación - CIIN1205P
# =============================================================

import database as db
import validaciones as val


# =============================================================
# OPCIÓN 1 — Registrar producto
# =============================================================
def registrar_producto():
    print("\n  --- REGISTRAR NUEVO PRODUCTO ---")

    if len(db.codigos) >= db.MAX_PRODUCTOS:
        print(f"  [ERROR] Límite de {db.MAX_PRODUCTOS} productos alcanzado.")
        return

    # Código: letras+números, inicia con letra, 3-10 chars, no duplicado
    while True:
        codigo = input("  Código del producto (ej. JET01): ").strip().upper()
        valido, msg = val.validar_codigo(codigo)
        if not valido:
            print(f"  [ERROR] {msg}")
            continue
        if codigo in db.codigos:
            print("  [ERROR] Ese código ya existe. Ingrese uno diferente.")
            continue
        break

    # Nombre: letras, números y caracteres como & % ( ) . -
    while True:
        nombre = input("  Nombre del producto (ej. M&M Mani 45g): ").strip()
        valido, msg = val.validar_nombre(nombre)
        if not valido:
            print(f"  [ERROR] {msg}")
        else:
            break

    # País: letras, espacios, puntos y guiones (EE.UU., U.S.A., Corea del Sur)
    while True:
        pais = input("  País de origen (ej. Colombia / EE.UU. / Corea del Sur): ").strip()
        valido, msg = val.validar_pais(pais)
        if not valido:
            print(f"  [ERROR] {msg}")
        else:
            break

    # Categoría: menú numérico
    print("  Categoría:")
    print("    1. Chocolates")
    print("    2. Caramelos")
    print("    3. Snacks")
    while True:
        opcion_cat = input("  Seleccione una opción (1/2/3): ").strip()
        if val.validar_categoria(opcion_cat):
            categoria = val.obtener_categoria(opcion_cat)
            break
        print("  [ERROR] Opción inválida. Ingrese 1, 2 o 3.")

    # Stock inicial: entero > STOCK_MINIMO y < STOCK_MAX
    while True:
        entrada = input(f"  Stock inicial (debe ser mayor a {db.STOCK_MINIMO} y menor a {val.STOCK_MAX}): ")
        valido, resultado = val.validar_stock(entrada, db.STOCK_MINIMO)
        if not valido:
            print(f"  [ERROR] {resultado}")
        else:
            stock = resultado
            break

    # Umbral: fijo para todos
    umbral = db.UMBRAL_FIJO
    print(f"  Umbral mínimo asignado automáticamente: {umbral} unidades.")

    # Precio de compra: real > 0 y < PRECIO_MAX
    while True:
        entrada = input(f"  Precio de compra en soles (S/) (máx. S/ {val.PRECIO_MAX:.0f}): ")
        valido, resultado = val.validar_precio(entrada)
        if not valido:
            print(f"  [ERROR] {resultado}")
        else:
            precio = resultado
            break

    # Precio de venta sugerido
    precio_venta = round(precio * (1 + db.MARGEN_VENTA), 2)

    # Fecha de vencimiento: DD/MM/AAAA, futura, año máximo realista
    while True:
        fecha = input(f"  Fecha de vencimiento (DD/MM/AAAA, máx. año {val.ANIO_MAX}): ").strip()
        valido, resultado = val.validar_fecha(fecha, debe_ser_futura=True)
        if not valido:
            print(f"  [ERROR] {resultado}")
        else:
            break

    # Guardar en listas paralelas
    db.codigos.append(codigo)
    db.nombres.append(nombre)
    db.paises.append(pais)
    db.categorias.append(categoria)
    db.stocks.append(stock)
    db.umbrales.append(umbral)
    db.precios.append(precio)
    db.vencimientos.append(fecha)

    # Guardar automáticamente
    db.guardar_inventario()

    print(f"\n  Producto '{nombre}' registrado correctamente.")
    print(f"  Precio de compra : S/ {precio:.2f}")
    print(f"  Precio de venta  : S/ {precio_venta:.2f} (margen {int(db.MARGEN_VENTA*100)}%)")


# =============================================================
# OPCIÓN 2 — Consultar stock
# =============================================================
def consultar_stock():
    print("\n  --- CONSULTAR STOCK ---")
    if not db.codigos:
        print("  No hay productos registrados.")
        return

    codigo = input("  Ingrese el código del producto: ").strip().upper()

    # Primero validar formato, luego buscar
    valido, msg = val.validar_codigo_busqueda(codigo)
    if not valido:
        print(f"  [ERROR] Código inválido: {msg}")
        return

    if codigo not in db.codigos:
        print(f"  Producto con código '{codigo}' no encontrado en el inventario.")
        return

    i = db.codigos.index(codigo)
    dias = val.calcular_dias_vencimiento(db.vencimientos[i])
    precio_venta = round(db.precios[i] * (1 + db.MARGEN_VENTA), 2)

    print(f"\n  Código    : {db.codigos[i]}")
    print(f"  Nombre    : {db.nombres[i]}")
    print(f"  País      : {db.paises[i]}")
    print(f"  Categoría : {db.categorias[i]}")
    print(f"  Stock     : {db.stocks[i]} uds  |  Umbral mínimo: {db.umbrales[i]} uds")
    print(f"  P.Compra  : S/ {db.precios[i]:.2f}")
    print(f"  P.Venta   : S/ {precio_venta:.2f}  (margen {int(db.MARGEN_VENTA*100)}%)")
    print(f"  Vence     : {db.vencimientos[i]}")

    if dias is None:
        print("  [AVISO] Fecha con formato inválido.")
    elif dias < 0:
        print(f"  [ALERTA] PRODUCTO VENCIDO hace {abs(dias)} día(s).")
    elif dias <= db.DIAS_ALERTA:
        print(f"  [ALERTA] Vence en {dias} día(s). Próximo a vencer.")
    else:
        print(f"  Vencimiento: OK ({dias} días restantes)")

    if db.stocks[i] < db.umbrales[i]:
        print(f"  [ALERTA] Stock bajo el umbral mínimo. Se recomienda reponer.")
    else:
        print(f"  Estado stock: OK")


# =============================================================
# OPCIÓN 3 — Alertas de vencimiento (ordenadas por urgencia)
# =============================================================
def alertar_vencimientos():
    print("\n  --- ALERTAS DE VENCIMIENTO ---")
    if not db.codigos:
        print("  No hay productos registrados.")
        return

    vencidos  = []
    proximos  = []
    invalidos = []

    for i in range(len(db.codigos)):
        dias = val.calcular_dias_vencimiento(db.vencimientos[i])
        if dias is None:
            invalidos.append(i)
        elif dias < 0:
            vencidos.append((i, dias))
        elif dias <= db.DIAS_ALERTA:
            proximos.append((i, dias))

    # Ordenar vencidos: los que vencieron hace más tiempo primero
    vencidos.sort(key=lambda x: x[1])
    # Ordenar próximos: los que vencen antes primero (más urgente)
    proximos.sort(key=lambda x: x[1])

    if vencidos:
        print("\n  PRODUCTOS VENCIDOS (ordenados por antigüedad):")
        print("  " + "-" * 56)
        for i, dias in vencidos:
            print(f"  [VENCIDO] {db.codigos[i]} | {db.nombres[i]} | hace {abs(dias)} día(s)")
    else:
        print("\n  Sin productos vencidos.")

    if proximos:
        print(f"\n  PRÓXIMOS A VENCER (<= {db.DIAS_ALERTA} días, ordenados por urgencia):")
        print("  " + "-" * 56)
        for i, dias in proximos:
            if dias == 0:
                print(f"  [HOY]     {db.codigos[i]} | {db.nombres[i]} | vence HOY")
            else:
                print(f"  [PRÓXIMO] {db.codigos[i]} | {db.nombres[i]} | vence en {dias} día(s)")
    else:
        print("  Sin productos próximos a vencer.")

    if invalidos:
        print("\n  [AVISO] Productos con fecha en formato incorrecto:")
        for i in invalidos:
            print(f"  {db.codigos[i]} | {db.nombres[i]} | Fecha: {db.vencimientos[i]}")


# =============================================================
# OPCIÓN 4 — Registrar venta
# Bloquea venta de productos vencidos
# Muestra advertencia si vence pronto y pide confirmación
# Registra precio de compra, precio de venta y margen
# =============================================================
def registrar_venta():
    print("\n  --- REGISTRAR VENTA ---")
    if not db.codigos:
        print("  No hay productos registrados.")
        return

    codigo = input("  Código del producto a vender: ").strip().upper()

    # Validar formato antes de buscar
    valido, msg = val.validar_codigo_busqueda(codigo)
    if not valido:
        print(f"  [ERROR] Código inválido: {msg}")
        return

    if codigo not in db.codigos:
        print(f"  Producto '{codigo}' no encontrado en el inventario.")
        return

    i = db.codigos.index(codigo)
    dias = val.calcular_dias_vencimiento(db.vencimientos[i])

    # Bloquear venta si está vencido
    if dias is not None and dias < 0:
        print(f"  [BLOQUEADO] El producto '{db.nombres[i]}' está VENCIDO hace {abs(dias)} día(s).")
        print("  No se puede vender un producto vencido.")
        return

    # Advertencia si vence pronto y pedir confirmación
    if dias is not None and 0 <= dias <= db.DIAS_ALERTA:
        print(f"  [ADVERTENCIA] Este producto vence en {dias} día(s).")
        confirmar = input("  ¿Desea continuar con la venta? (s/n): ").strip().lower()
        if confirmar != "s":
            print("  Venta cancelada.")
            return

    print(f"  Producto : {db.nombres[i]}")
    print(f"  Stock    : {db.stocks[i]} unidades disponibles")

    # Validar cantidad
    while True:
        try:
            cantidad = int(input("  Cantidad a vender: "))
            if cantidad <= 0:
                print("  [ERROR] La cantidad debe ser mayor a 0.")
            elif cantidad > db.stocks[i]:
                print(f"  [ERROR] Stock insuficiente. Máximo: {db.stocks[i]} unidades.")
            else:
                break
        except ValueError:
            print("  [ERROR] Ingrese un número entero válido.")

    # Calcular precios
    precio_compra_u = db.precios[i]
    precio_venta_u  = round(precio_compra_u * (1 + db.MARGEN_VENTA), 2)
    total_venta     = round(cantidad * precio_venta_u, 2)
    margen_total    = round(total_venta - (cantidad * precio_compra_u), 2)

    stock_anterior = db.stocks[i]
    db.stocks[i]  -= cantidad
    stock_nuevo    = db.stocks[i]

    # Registrar en historial y guardar automáticamente
    db.guardar_historial_venta(
        db.codigos[i], db.nombres[i], cantidad,
        precio_venta_u, total_venta, stock_anterior, stock_nuevo
    )
    db.guardar_inventario()

    print(f"\n  Venta registrada correctamente.")
    print(f"  Unidades vendidas  : {cantidad}")
    print(f"  Precio de compra   : S/ {precio_compra_u:.2f} x unidad")
    print(f"  Precio de venta    : S/ {precio_venta_u:.2f} x unidad")
    print(f"  Total venta        : S/ {total_venta:.2f}")
    print(f"  Margen de ganancia : S/ {margen_total:.2f}")
    print(f"  Stock anterior     : {stock_anterior} uds  →  Stock nuevo: {stock_nuevo} uds")

    if db.stocks[i] < db.umbrales[i]:
        print(f"  [ALERTA] Stock bajó del umbral mínimo ({db.umbrales[i]} uds). Reponer pronto.")

# =============================================================
# OPCIÓN 5 — Reponer stock
# Registra costo, proveedor y nueva fecha de vencimiento
# =============================================================
def reponer_stock():
    print("\n  --- REPONER STOCK ---")
    if not db.codigos:
        print("  No hay productos registrados.")
        return

    codigo = input("  Código del producto a reponer: ").strip().upper()

    valido, msg = val.validar_codigo_busqueda(codigo)
    if not valido:
        print(f"  [ERROR] Código inválido: {msg}")
        return

    if codigo not in db.codigos:
        print(f"  Producto '{codigo}' no encontrado.")
        return

    i = db.codigos.index(codigo)
    print(f"  Producto     : {db.nombres[i]}")
    print(f"  Stock actual : {db.stocks[i]} unidades | Vence: {db.vencimientos[i]}")

    # Cantidad a reponer
    while True:
        try:
            cantidad = int(input("  Cantidad a reponer: "))
            if cantidad <= 0:
                print("  [ERROR] La cantidad debe ser mayor a 0.")
            elif cantidad > val.STOCK_MAX:
                print(f"  [ERROR] La cantidad no puede superar {val.STOCK_MAX} unidades.")
            else:
                break
        except ValueError:
            print("  [ERROR] Ingrese un número entero válido.")

    # Precio de compra de la reposición
    while True:
        entrada = input("  Precio de compra unitario de esta reposición (S/): ")
        valido, resultado = val.validar_precio(entrada)
        if not valido:
            print(f"  [ERROR] {resultado}")
        else:
            precio_rep = resultado
            break

    costo_total = round(cantidad * precio_rep, 2)

    # Proveedor
    proveedor = input("  Proveedor (ej. Distribuidora Lima S.A.C.): ").strip()
    if not proveedor:
        proveedor = "No especificado"

    # Nueva fecha de vencimiento del lote repuesto
    print("  Nueva fecha de vencimiento del lote repuesto:")
    while True:
        nueva_fecha = input("  Fecha (DD/MM/AAAA): ").strip()
        valido, resultado = val.validar_fecha(nueva_fecha, debe_ser_futura=True)
        if not valido:
            print(f"  [ERROR] {resultado}")
        else:
            break

    # Actualizar stock y fecha de vencimiento
    stock_anterior    = db.stocks[i]
    db.stocks[i]     += cantidad
    db.precios[i]     = precio_rep      # actualizar precio al nuevo costo
    db.vencimientos[i] = nueva_fecha   # actualizar fecha al nuevo lote

    # Registrar en historial y guardar automáticamente
    db.guardar_historial_reposicion(
        db.codigos[i], db.nombres[i], cantidad,
        precio_rep, costo_total, proveedor, nueva_fecha
    )
    db.guardar_inventario()

    print(f"\n  Reposición registrada correctamente.")
    print(f"  Unidades añadidas    : {cantidad}")
    print(f"  Stock anterior       : {stock_anterior}  →  Stock nuevo: {db.stocks[i]}")
    print(f"  Precio compra unit.  : S/ {precio_rep:.2f}")
    print(f"  Costo total reposic. : S/ {costo_total:.2f}")
    print(f"  Proveedor            : {proveedor}")
    print(f"  Nueva fecha venc.    : {nueva_fecha}")

    if db.stocks[i] >= db.umbrales[i]:
        print(f"  Estado stock: OK (supera umbral de {db.umbrales[i]} uds)")
    else:
        print(f"  [AVISO] El stock sigue bajo el umbral mínimo ({db.umbrales[i]} uds).")


# =============================================================
# OPCIÓN 6 — Reporte completo de inventario
# Con resumen totales y filtros
# =============================================================
def generar_reporte():
    print("\n  --- REPORTE DE INVENTARIO ---")
    print("  Filtrar por:")
    print("    1. Todos los productos")
    print("    2. Por categoría")
    print("    3. Productos con stock bajo")
    print("    4. Productos vencidos")
    print("    5. Productos próximos a vencer")
    print("    6. Por país de origen")

    while True:
        try:
            filtro = int(input("  Seleccione filtro (1-6): "))
            if 1 <= filtro <= 6:
                break
            print("  [ERROR] Ingrese un número entre 1 y 6.")
        except ValueError:
            print("  [ERROR] Ingrese un número entero válido.")

    # Determinar índices a mostrar según filtro
    indices = []
    if filtro == 1:
        indices = list(range(len(db.codigos)))
    elif filtro == 2:
        print("  Categorías: 1.Chocolates  2.Caramelos  3.Snacks")
        while True:
            op = input("  Seleccione (1/2/3): ").strip()
            if val.validar_categoria(op):
                cat_buscada = val.obtener_categoria(op)
                break
            print("  [ERROR] Opción inválida.")
        indices = [i for i in range(len(db.codigos)) if db.categorias[i] == cat_buscada]
    elif filtro == 3:
        indices = [i for i in range(len(db.codigos)) if db.stocks[i] < db.umbrales[i]]
    elif filtro == 4:
        indices = [i for i in range(len(db.codigos))
                   if val.calcular_dias_vencimiento(db.vencimientos[i]) is not None
                   and val.calcular_dias_vencimiento(db.vencimientos[i]) < 0]
    elif filtro == 5:
        indices = [i for i in range(len(db.codigos))
                   if val.calcular_dias_vencimiento(db.vencimientos[i]) is not None
                   and 0 <= val.calcular_dias_vencimiento(db.vencimientos[i]) <= db.DIAS_ALERTA]
    elif filtro == 6:
        pais_buscar = input("  Ingrese país de origen: ").strip().lower()
        indices = [i for i in range(len(db.codigos)) if pais_buscar in db.paises[i].lower()]

    if not indices:
        print("  No se encontraron productos con ese filtro.")
        return

    print(f"\n  {'='*60}")
    print(f"  REPORTE — {len(indices)} producto(s) encontrado(s)")
    print(f"  {'='*60}")

    total_uds   = 0
    total_valor = 0
    n_vencidos  = 0
    n_proximos  = 0
    n_bajo      = 0

    for i in indices:
        dias = val.calcular_dias_vencimiento(db.vencimientos[i])
        precio_venta = round(db.precios[i] * (1 + db.MARGEN_VENTA), 2)
        valor_stock  = round(db.stocks[i] * db.precios[i], 2)

        if dias is None:
            estado_venc = "Fecha inválida"
        elif dias < 0:
            estado_venc = f"VENCIDO hace {abs(dias)} día(s)"
            n_vencidos += 1
        elif dias <= db.DIAS_ALERTA:
            estado_venc = f"PRÓXIMO ({dias} días)"
            n_proximos += 1
        else:
            estado_venc = f"OK ({dias} días)"

        estado_stock = "STOCK BAJO" if db.stocks[i] < db.umbrales[i] else "OK"
        if db.stocks[i] < db.umbrales[i]:
            n_bajo += 1

        total_uds   += db.stocks[i]
        total_valor += valor_stock

        print(f"\n  [{i+1}] {db.codigos[i]} — {db.nombres[i]}")
        print(f"       País      : {db.paises[i]}  |  Categoría: {db.categorias[i]}")
        print(f"       Stock     : {db.stocks[i]} uds  |  Umbral: {db.umbrales[i]}  |  {estado_stock}")
        print(f"       P.Compra  : S/ {db.precios[i]:.2f}  |  P.Venta: S/ {precio_venta:.2f}")
        print(f"       Val.stock : S/ {valor_stock:.2f}  |  Venc: {estado_venc}")

    # Resumen totales
    print(f"\n  {'='*60}")
    print(f"  RESUMEN GENERAL")
    print(f"  {'='*60}")
    print(f"  Total de productos  : {len(indices)}")
    print(f"  Total de unidades   : {total_uds} uds")
    print(f"  Valor total compra  : S/ {round(total_valor, 2):.2f}")
    print(f"  Productos vencidos  : {n_vencidos}")
    print(f"  Próximos a vencer   : {n_proximos}")
    print(f"  Con stock bajo      : {n_bajo}")
    print(f"  {'='*60}")
