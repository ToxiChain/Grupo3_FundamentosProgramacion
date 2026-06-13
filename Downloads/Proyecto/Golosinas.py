import csv
import os
import datetime

MAX_PRODUCTOS  = 50      # límite máximo de productos en el inventario
DIAS_ALERTA    = 30      # días mínimos para emitir alerta de vencimiento
UMBRAL_FIJO    = 10      # umbral mínimo igual para todos los productos
STOCK_MINIMO   = 12      # stock inicial mínimo permitido al registrar

# -------------------------------------------------------------
# LISTAS PARALELAS 
# -------------------------------------------------------------

codigos      = []
nombres      = []
paises       = []
categorias   = []
stocks       = []
umbrales     = []
precios      = []
vencimientos = []   

ARCHIVO_INVENTARIO = "inventario.csv"

# =============================================================
# FUNCIÓN: cargar_inventario
# Lee el archivo CSV y carga los datos en las listas paralelas
# =============================================================

def cargar_inventario():
    if not os.path.exists(ARCHIVO_INVENTARIO):
        cargar_datos_ejemplo()
        return

    try:
        with open(ARCHIVO_INVENTARIO, "r", encoding="utf-8") as archivo:
            lector = csv.reader(archivo)
            next(lector)  # saltar encabezado
            for fila in lector:
                codigos.append(fila[0])
                nombres.append(fila[1])
                paises.append(fila[2])
                categorias.append(fila[3])
                stocks.append(int(fila[4]))
                umbrales.append(int(fila[5]))
                precios.append(float(fila[6]))
                vencimientos.append(fila[7])

    except FileNotFoundError:
        print("  [ERROR] No se encontró el archivo inventario.csv.")
        cargar_datos_ejemplo()

    except OSError as e:
        print(f"  [ERROR] Error al leer el archivo: {e}")
        cargar_datos_ejemplo()

    except Exception as e:
        print(f"  [ERROR] Error inesperado al cargar inventario: {e}")


# =============================================================
# FUNCIÓN: guardar_inventario
# Escribe todas las listas paralelas en el archivo CSV
# =============================================================

def guardar_inventario():
    try:
        with open(ARCHIVO_INVENTARIO, "w", newline="", encoding="utf-8") as archivo:
            escritor = csv.writer(archivo)
            escritor.writerow(["codigo", "nombre", "pais", "categoria",
                                "stock", "umbral", "precio_compra", "vencimiento"])
            for i in range(len(codigos)):
                escritor.writerow([
                    codigos[i], nombres[i], paises[i], categorias[i],
                    stocks[i], umbrales[i], precios[i], vencimientos[i]
                ])
        print("  Inventario guardado correctamente.")

    except OSError as e:
        print(f"  [ERROR] No se pudo guardar el archivo: {e}")

    except Exception as e:
        print(f"  [ERROR] Error inesperado al guardar: {e}")


# =============================================================
# FUNCIÓN: cargar_datos_ejemplo
# Precarga de productos para prueba
# =============================================================

def cargar_datos_ejemplo():
    datos = [
        ("JET01", "Jet Chocolate 100g",    "Colombia",     "Chocolates", 48, UMBRAL_FIJO, 1.20, "15/08/2027"),
        ("BBB02", "Bon Bon Bum Fresa",     "Colombia",     "Caramelos",  15, UMBRAL_FIJO, 0.40, "20/06/2026"),
        ("LOT03", "Snack Lotte Coreano",   "Corea del Sur","Snacks",     50, UMBRAL_FIJO, 3.50, "01/05/2026"),
        ("MNM04", "M&M Mani 45g",          "Estados Unidos","Chocolates", 30, UMBRAL_FIJO, 2.10, "10/09/2027"),
        ("HRS05", "Haribo Gold Bears 80g", "Alemania",     "Caramelos",  20, UMBRAL_FIJO, 1.80, "25/06/2026"),
    ]
    for d in datos:
        codigos.append(d[0])
        nombres.append(d[1])
        paises.append(d[2])
        categorias.append(d[3])
        stocks.append(d[4])
        umbrales.append(d[5])
        precios.append(d[6])
        vencimientos.append(d[7])

# =============================================================
# FUNCIÓN: calcular_dias_vencimiento
# Devuelve los días que faltan para que venza un producto.
# Negativo = ya venció.
# =============================================================

def calcular_dias_vencimiento(fecha_str):
    try:
        partes     = fecha_str.strip().split("/")
        dia        = int(partes[0])
        mes        = int(partes[1])
        anio       = int(partes[2])
        fecha_venc = datetime.datetime(anio, mes, dia)
        hoy        = datetime.datetime.now()
        return (fecha_venc - hoy).days

    except (ValueError, IndexError):
        return None

# =============================================================
# FUNCIÓN: validar_fecha
# Verifica que la cadena tenga el formato DD/MM/AAAA correcto
# =============================================================

def validar_fecha(fecha_str):
    try:
        partes = fecha_str.strip().split("/")
        if len(partes) != 3:
            return False
        dia  = int(partes[0])
        mes  = int(partes[1])
        anio = int(partes[2])
        datetime.datetime(anio, mes, dia)
        return True
    except (ValueError, IndexError):
        return False

# =============================================================
# FUNCIÓN: validar_codigo
# Solo letras y números, mínimo 3 y máximo 10 caracteres,
# sin caracteres especiales como @, #, /, etc.
# =============================================================

def validar_codigo(codigo):
    if len(codigo) < 3 or len(codigo) > 10:
        return False, "El código debe tener entre 3 y 10 caracteres."
    for caracter in codigo:
        if not (caracter.isalpha() or caracter.isdigit()):
            return False, "El código solo puede contener letras y números, sin caracteres especiales."
    return True, ""

# =============================================================
# FUNCIÓN: validar_texto
# Solo letras, espacios y algunos caracteres permitidos.
# Mínimo 4 caracteres, sin números ni símbolos raros.
# =============================================================

def validar_texto(texto, campo):
    if len(texto) < 4:
        return False, f"El {campo} debe tener mínimo 4 letras."
    for caracter in texto:
        if not (caracter.isalpha() or caracter.isspace() or caracter in ".-&'()"):
            return False, f"El {campo} no puede contener números ni caracteres especiales como @, #, /."
    return True, ""

# =============================================================
# FUNCIÓN: registrar_producto
# Solicita y valida los datos de un nuevo producto
# =============================================================

def registrar_producto():
    print("\n  --- REGISTRAR NUEVO PRODUCTO ---")

    if len(codigos) >= MAX_PRODUCTOS:
        print(f"  [ERROR] Se alcanzó el límite de {MAX_PRODUCTOS} productos.")
        return

    # Código: solo letras y números, sin caracteres especiales, no duplicado
    while True:
        codigo = input("  Código del producto (ej. JET01, solo letras y números): ").strip().upper()
        if codigo == "":
            print("  [ERROR] El código no puede estar vacío. Reingrese.")
            continue
        valido, mensaje = validar_codigo(codigo)
        if not valido:
            print(f"  [ERROR] {mensaje}")
            continue
        if codigo in codigos:
            print("  [ERROR] Ese código ya existe. Reingrese uno diferente.")
            continue
        break

    # Nombre: mínimo 4 letras, sin números ni símbolos
    while True:
        nombre = input("  Nombre del producto (mín. 4 letras): ").strip()
        if nombre == "":
            print("  [ERROR] El nombre no puede estar vacío. Reingrese.")
            continue
        valido, mensaje = validar_texto(nombre, "nombre del producto")
        if not valido:
            print(f"  [ERROR] {mensaje}")
            continue
        break

    # País de origen: mínimo 4 letras, sin números ni símbolos
    while True:
        pais = input("  País de origen (mín. 4 letras, ej. Colombia): ").strip()
        if pais == "":
            print("  [ERROR] El país no puede estar vacío. Reingrese.")
            continue
        valido, mensaje = validar_texto(pais, "país de origen")
        if not valido:
            print(f"  [ERROR] {mensaje}")
            continue
        break

    # Categoría: solo opciones válidas
    categorias_validas = ["chocolates", "caramelos", "snacks"]
    while True:
        categoria = input("  Categoría (Chocolates / Caramelos / Snacks): ").strip()
        if categoria.lower() not in categorias_validas:
            print("  [ERROR] Categoría inválida. Elija entre: Chocolates, Caramelos o Snacks.")
        else:
            categoria = categoria.capitalize()
            break

    # Stock inicial: entero mayor a STOCK_MINIMO (12)
    while True:
        try:
            stock = int(input(f"  Stock inicial (debe ser mayor a {STOCK_MINIMO} unidades): "))
            if stock <= STOCK_MINIMO:
                print(f"  [ERROR] El stock inicial debe ser mayor a {STOCK_MINIMO} unidades. Reingrese.")
            else:
                break
        except ValueError:
            print("  [ERROR] Ingrese un número entero válido.")

    # Umbral mínimo: fijo para todos (UMBRAL_FIJO = 10)
    umbral = UMBRAL_FIJO
    print(f"  Umbral mínimo de stock: {umbral} unidades (valor fijo del sistema).")

    # Precio de compra: real mayor a 0
    while True:
        try:
            precio = float(input("  Precio de compra en soles (S/): "))
            if precio <= 0:
                print("  [ERROR] El precio debe ser mayor a 0. Reingrese.")
            else:
                break
        except ValueError:
            print("  [ERROR] Ingrese un número válido (ej. 1.50).")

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

    # Mostrar próximos a vencer
    if proximos:
        print(f"\n  PROXIMOS A VENCER (<= {DIAS_ALERTA} dias):")
        print("  " + "-" * 50)
        for i, dias in proximos:
            print(f"  [!] {codigos[i]} | {nombres[i]} | vence en {dias} dia(s)")
    else:
        print("  Sin productos proximos a vencer.")

    # Errores de formato
    if sin_formato:
        print("\n  [AVISO] Productos con fecha en formato incorrecto:")
        for i in sin_formato:
            print(f"       {codigos[i]} | {nombres[i]} | Fecha: {vencimientos[i]}")

# =============================================================
# FUNCIÓN: registrar_venta
# Descuenta unidades vendidas del stock del producto
# =============================================================

def registrar_venta():
    print("\n  --- REGISTRAR VENTA ---")

    if len(codigos) == 0:
        print("  No hay productos registrados aún.")
        return

    codigo_buscar = input("  Código del producto vendido: ").strip().upper()

    if codigo_buscar not in codigos:
        print(f"  Producto con código '{codigo_buscar}' no encontrado.")
        return

    i = codigos.index(codigo_buscar)
    print(f"  Producto : {nombres[i]}")
    print(f"  Stock    : {stocks[i]} unidades disponibles")

    # Validar cantidad a vender
    while True:
        try:
            cantidad = int(input("  Cantidad a vender: "))
            if cantidad <= 0:
                print("  [ERROR] La cantidad debe ser mayor a 0. Reingrese.")
            elif cantidad > stocks[i]:
                print(f"  [ERROR] Stock insuficiente. Máximo disponible: {stocks[i]} unidades.")
            else:
                break
        except ValueError:
            print("  [ERROR] Ingrese un número entero válido.")

    # Actualizar stock
    stocks[i] -= cantidad
    total_venta = round(cantidad * precios[i], 2)

    print(f"\n  Venta registrada correctamente.")
    print(f"  Unidades vendidas : {cantidad}")
    print(f"  Stock restante    : {stocks[i]} unidades")
    print(f"  Total (P.Compra)  : S/ {total_venta:.2f}")

    # Alerta post-venta
    if stocks[i] < umbrales[i]:
        print(f"  [ALERTA] El stock de '{nombres[i]}' bajó del umbral mínimo. Reponer pronto.")

# =============================================================
# FUNCIÓN: reponer_stock
# Suma unidades al stock de un producto existente
# =============================================================

def reponer_stock():
    print("\n  --- REPONER STOCK ---")

    if len(codigos) == 0:
        print("  No hay productos registrados aún.")
        return

    codigo_buscar = input("  Código del producto a reponer: ").strip().upper()

    if codigo_buscar not in codigos:
        print(f"  Producto con código '{codigo_buscar}' no encontrado.")
        return

    i = codigos.index(codigo_buscar)
    print(f"  Producto     : {nombres[i]}")
    print(f"  Stock actual : {stocks[i]} unidades")

    # Validar cantidad a reponer
    while True:
        try:
            cantidad = int(input("  Cantidad a reponer: "))
            if cantidad <= 0:
                print("  [ERROR] La cantidad debe ser mayor a 0. Reingrese.")
            else:
                break
        except ValueError:
            print("  [ERROR] Ingrese un número entero válido.")

    # Actualizar stock
    stocks[i] += cantidad
    print(f"\n  Reposición registrada correctamente.")
    print(f"  Unidades añadidas : {cantidad}")
    print(f"  Stock nuevo       : {stocks[i]} unidades")

    # Verificar si ya superó el umbral
    if stocks[i] >= umbrales[i]:
        print(f"  Estado stock      : OK (por encima del umbral mínimo de {umbrales[i]})")
    else:
        print(f"  [AVISO] El stock sigue por debajo del umbral mínimo ({umbrales[i]} unidades).")

# =============================================================
# FUNCIÓN: generar_reporte
# Muestra el inventario completo con todos los datos
# =============================================================

def generar_reporte():
    print("\n  === REPORTE COMPLETO DE INVENTARIO ===")

    if len(codigos) == 0:
        print("  No hay productos registrados aún.")
        return

    print(f"  Total de productos: {len(codigos)}")
    print("  " + "=" * 60)

    for i in range(len(codigos)):
        dias = calcular_dias_vencimiento(vencimientos[i])

        # Determinar estado de vencimiento
        if dias is None:
            estado_venc = "Fecha invalida"
        elif dias < 0:
            estado_venc = f"VENCIDO hace {abs(dias)} dia(s)"
        elif dias <= DIAS_ALERTA:
            estado_venc = f"PROXIMO ({dias} dias)"
        else:
            estado_venc = f"OK ({dias} dias)"

        # Determinar estado de stock
        estado_stock = "STOCK BAJO" if stocks[i] < umbrales[i] else "OK"

        print(f"\n  [{i+1}] {codigos[i]} - {nombres[i]}")
        print(f"       Pais      : {paises[i]}  |  Categoria: {categorias[i]}")
        print(f"       Stock     : {stocks[i]} uds  |  Umbral: {umbrales[i]} uds  |  Stock: {estado_stock}")
        print(f"       P.Compra  : S/ {precios[i]:.2f}")
        print(f"       Vence     : {vencimientos[i]}  |  Estado: {estado_venc}")

    print("\n  " + "=" * 60)

# =============================================================
# FUNCIÓN: mostrar_menu
# Muestra las opciones del menú principal
# =============================================================

def mostrar_menu():
    print("\n" + "=" * 55)
    print("    SISTEMA DE INVENTARIO - DELICIAS DEL MUNDO")
    print("=" * 55)
    print("  1. Registrar producto")
    print("  2. Consultar stock de un producto")
    print("  3. Alertas de vencimiento")
    print("  4. Registrar venta")
    print("  5. Reponer stock de un producto")
    print("  6. Reporte completo de inventario")
    print("  7. Guardar y salir")
    print("=" * 55)

# =============================================================
# PROGRAMA PRINCIPAL
# =============================================================

def main():
    print("\n  Bienvenido al Sistema de Inventario - Delicias del Mundo :D")
    cargar_inventario()

    continuar = True
    while continuar:
        mostrar_menu()

        # Validar opción del menú
        while True:
            try:
                opcion = int(input("  Seleccione una opción (1-7): "))
                if 1 <= opcion <= 7:
                    break
                else:
                    print("  [ERROR] Opción inválida. Ingrese un número entre 1 y 7.")
            except ValueError:
                print("  [ERROR] Ingrese un número entero válido.")

        if opcion == 1:
            registrar_producto()
        elif opcion == 2:
            consultar_stock()
        elif opcion == 3:
            alertar_vencimientos()
        elif opcion == 4:
            registrar_venta()
        elif opcion == 5:
            reponer_stock()
        elif opcion == 6:
            generar_reporte()
        elif opcion == 7:
            guardar_inventario()
            print("\n  Sistema cerrado. Hasta pronto!")
            continuar = False

# Punto de entrada del programa
if __name__ == "__main__":
    main()
