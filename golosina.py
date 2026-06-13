    # Fecha de vencimiento: formato DD/MM/AAAA y debe ser futura
    while True:
        fecha = input("  Fecha de vencimiento (DD/MM/AAAA): ").strip()
        if not validar_fecha(fecha):
            print("  [ERROR] Fecha inválida o formato incorrecto. Use DD/MM/AAAA (ej. 31/12/2026).")
            continue
        dias = calcular_dias_vencimiento(fecha)
        if dias is not None and dias <= 0:
            print("  [ERROR] La fecha de vencimiento debe ser una fecha futura. Reingrese.")
            continue
        break

    # Guardar en listas paralelas
    codigos.append(codigo)
    nombres.append(nombre)
    paises.append(pais)
    categorias.append(categoria)
    stocks.append(stock)
    umbrales.append(umbral)
    precios.append(precio)
    vencimientos.append(fecha)

    print(f"\n  Producto '{nombre}' registrado correctamente.")
    print(f"  Umbral mínimo asignado: {umbral} unidades.")

# =============================================================
# FUNCIÓN: consultar_stock
# Busca un producto por código y muestra sus datos
# =============================================================

def consultar_stock():
    print("\n  --- CONSULTAR STOCK ---")

    if len(codigos) == 0:
        print("  No hay productos registrados aún.")
        return

    codigo_buscar = input("  Ingrese el código del producto: ").strip().upper()

    if codigo_buscar in codigos:
        i = codigos.index(codigo_buscar)
        dias = calcular_dias_vencimiento(vencimientos[i])

        print(f"\n  Código    : {codigos[i]}")
        print(f"  Nombre    : {nombres[i]}")
        print(f"  País      : {paises[i]}")
        print(f"  Categoría : {categorias[i]}")
        print(f"  Stock     : {stocks[i]} unidades  |  Umbral: {umbrales[i]} unidades")
        print(f"  P.Compra  : S/ {precios[i]:.2f}")
        print(f"  Vence     : {vencimientos[i]}")

        # Alerta de vencimiento
        if dias is None:
            print("  [AVISO] Fecha de vencimiento con formato inválido.")
        elif dias < 0:
            print(f"  [ALERTA] PRODUCTO VENCIDO hace {abs(dias)} día(s).")
        elif dias <= DIAS_ALERTA:
            print(f"  [ALERTA] Vence en {dias} día(s). Próximo a vencer.")
        else:
            print(f"  Vencimiento: OK ({dias} días restantes)")

        # Alerta de stock bajo
        if stocks[i] < umbrales[i]:
            print(f"  [ALERTA] Stock bajo el umbral mínimo. Se recomienda reponer.")
        else:
            print(f"  Estado stock: OK")
    else:
        print(f"  Producto con código '{codigo_buscar}' no encontrado.")

# =============================================================
# FUNCIÓN: alertar_vencimientos
# Clasifica todos los productos según sus días para vencer
# =============================================================

def alertar_vencimientos():
    print("\n  --- ALERTAS DE VENCIMIENTO ---")

    if len(codigos) == 0:
        print("  No hay productos registrados aún.")
        return

    vencidos    = []
    proximos    = []
    sin_formato = []

    for i in range(len(codigos)):
        dias = calcular_dias_vencimiento(vencimientos[i])
        if dias is None:
            sin_formato.append(i)
        elif dias < 0:
            vencidos.append((i, dias))
        elif dias <= DIAS_ALERTA:
            proximos.append((i, dias))

    # Mostrar vencidos
    if vencidos:
        print("\n  PRODUCTOS VENCIDOS:")
        print("  " + "-" * 50)
        for i, dias in vencidos:
            print(f"  [X] {codigos[i]} | {nombres[i]} | vencio hace {abs(dias)} dia(s)")
    else:
        print("\n  Sin productos vencidos.")