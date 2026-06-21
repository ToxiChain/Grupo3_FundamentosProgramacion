# =============================================================
# database.py
# Módulo de datos: listas paralelas, carga y guardado CSV,
# historial de ventas y reposiciones
# =============================================================

import csv
import os
import datetime

# -------------------------------------------------------------
# CONSTANTES DEL SISTEMA
# -------------------------------------------------------------
MAX_PRODUCTOS  = 150      # límite máximo de productos
DIAS_ALERTA    = 30      # días para alerta de vencimiento próximo
UMBRAL_FIJO    = 10      # umbral mínimo fijo para todos los productos
STOCK_MINIMO   = 12      # stock inicial mínimo al registrar
MARGEN_VENTA   = 0.35    # margen de ganancia sobre precio de compra

# -------------------------------------------------------------
# LISTAS PARALELAS — inventario
# -------------------------------------------------------------
codigos      = []   # str  : código único del producto (ej. JET01)
nombres      = []   # str  : nombre comercial
paises       = []   # str  : país de origen
categorias   = []   # str  : Chocolates / Caramelos / Snacks
stocks       = []   # int  : unidades disponibles
umbrales     = []   # int  : mínimo antes de alerta (= UMBRAL_FIJO)
precios      = []   # float: precio de compra por unidad
vencimientos = []   # str  : fecha DD/MM/AAAA

# -------------------------------------------------------------
# LISTAS PARALELAS — historial de ventas
# -------------------------------------------------------------
hist_fecha      = []   # str  : fecha y hora de la venta
hist_codigo     = []   # str  : código del producto vendido
hist_nombre     = []   # str  : nombre del producto
hist_cantidad   = []   # int  : unidades vendidas
hist_precio_u   = []   # float: precio de venta unitario
hist_total      = []   # float: total de la venta
hist_stock_ant  = []   # int  : stock antes de la venta
hist_stock_new  = []   # int  : stock después de la venta

# -------------------------------------------------------------
# LISTAS PARALELAS — historial de reposiciones
# -------------------------------------------------------------
rep_fecha       = []   # str  : fecha y hora de la reposición
rep_codigo      = []   # str  : código del producto
rep_nombre      = []   # str  : nombre del producto
rep_cantidad    = []   # int  : unidades repuestas
rep_precio_u    = []   # float: precio de compra unitario de la reposición
rep_total       = []   # float: costo total de la reposición
rep_proveedor   = []   # str  : proveedor de la reposición
rep_vencimiento = []   # str  : nueva fecha de vencimiento del lote

# Rutas de archivos
ARCHIVO_INVENTARIO   = "inventario.csv"
ARCHIVO_VENTAS       = "historial_ventas.csv"
ARCHIVO_REPOSICIONES = "historial_reposiciones.csv"


# =============================================================
# FUNCIÓN: cargar_inventario
# =============================================================
def cargar_inventario():
    if not os.path.exists(ARCHIVO_INVENTARIO):
        cargar_datos_ejemplo()
        return
    try:
        with open(ARCHIVO_INVENTARIO, "r", encoding="utf-8") as f:
            lector = csv.reader(f)
            encabezado = next(lector)
            for fila in lector:
                if len(fila) < 8:
                    continue  # saltar filas incompletas
                try:
                    codigos.append(fila[0].strip())
                    nombres.append(fila[1].strip())
                    paises.append(fila[2].strip())
                    categorias.append(fila[3].strip())
                    stocks.append(int(fila[4]))
                    umbrales.append(int(fila[5]))
                    precios.append(float(fila[6]))
                    vencimientos.append(fila[7].strip())
                except (ValueError, IndexError):
                    print(f"  [AVISO] Fila ignorada por datos inválidos: {fila}")
    except FileNotFoundError:
        print("  [ERROR] No se encontró inventario.csv.")
        cargar_datos_ejemplo()
    except OSError as e:
        print(f"  [ERROR] Error al leer el archivo: {e}")
        cargar_datos_ejemplo()
    except Exception as e:
        print(f"  [ERROR] Error inesperado al cargar: {e}")


# =============================================================
# FUNCIÓN: guardar_inventario
# =============================================================
def guardar_inventario():
    try:
        with open(ARCHIVO_INVENTARIO, "w", newline="", encoding="utf-8") as f:
            w = csv.writer(f)
            w.writerow(["codigo","nombre","pais","categoria",
                        "stock","umbral","precio_compra","vencimiento"])
            for i in range(len(codigos)):
                w.writerow([codigos[i], nombres[i], paises[i], categorias[i],
                            stocks[i], umbrales[i], precios[i], vencimientos[i]])
        print("  Inventario guardado en inventario.csv")
    except OSError as e:
        print(f"  [ERROR] No se pudo guardar inventario: {e}")
    except Exception as e:
        print(f"  [ERROR] Error inesperado al guardar: {e}")


# =============================================================
# FUNCIÓN: guardar_historial_venta
# Registra una venta en historial_ventas.csv
# =============================================================
def guardar_historial_venta(codigo, nombre, cantidad, precio_venta_u, total, stock_ant, stock_new):
    fecha = datetime.datetime.now().strftime("%d/%m/%Y %H:%M")
    hist_fecha.append(fecha)
    hist_codigo.append(codigo)
    hist_nombre.append(nombre)
    hist_cantidad.append(cantidad)
    hist_precio_u.append(precio_venta_u)
    hist_total.append(total)
    hist_stock_ant.append(stock_ant)
    hist_stock_new.append(stock_new)
    try:
        existe = os.path.exists(ARCHIVO_VENTAS)
        with open(ARCHIVO_VENTAS, "a", newline="", encoding="utf-8") as f:
            w = csv.writer(f)
            if not existe:
                w.writerow(["fecha","codigo","nombre","cantidad",
                            "precio_venta_unit","total_venta","stock_anterior","stock_nuevo"])
            w.writerow([fecha, codigo, nombre, cantidad,
                        precio_venta_u, total, stock_ant, stock_new])
    except OSError as e:
        print(f"  [ERROR] No se pudo guardar el historial de ventas: {e}")


# =============================================================
# FUNCIÓN: guardar_historial_reposicion
# Registra una reposición en historial_reposiciones.csv
# =============================================================
def guardar_historial_reposicion(codigo, nombre, cantidad, precio_u, total, proveedor, nuevo_venc):
    fecha = datetime.datetime.now().strftime("%d/%m/%Y %H:%M")
    rep_fecha.append(fecha)
    rep_codigo.append(codigo)
    rep_nombre.append(nombre)
    rep_cantidad.append(cantidad)
    rep_precio_u.append(precio_u)
    rep_total.append(total)
    rep_proveedor.append(proveedor)
    rep_vencimiento.append(nuevo_venc)
    try:
        existe = os.path.exists(ARCHIVO_REPOSICIONES)
        with open(ARCHIVO_REPOSICIONES, "a", newline="", encoding="utf-8") as f:
            w = csv.writer(f)
            if not existe:
                w.writerow(["fecha","codigo","nombre","cantidad",
                            "precio_compra_unit","costo_total",
                            "proveedor","nuevo_vencimiento"])
            w.writerow([fecha, codigo, nombre, cantidad,
                        precio_u, total, proveedor, nuevo_venc])
    except OSError as e:
        print(f"  [ERROR] No se pudo guardar el historial de reposiciones: {e}")


# =============================================================
# FUNCIÓN: cargar_datos_ejemplo
# Precarga 50 productos de muestra para cumplir el requisito
# ABET de manejar al menos 50 registros sin fallos
# =============================================================
def cargar_datos_ejemplo():
    anio = datetime.datetime.now().year
    datos = [
        # ── CHOCOLATES (17 productos) ─────────────────────────────────────
        ("JET01", "Jet Chocolate 100g",          "Colombia",      "Chocolates", 48, UMBRAL_FIJO, 1.20, f"15/08/{anio+1}"),
        ("MNM04", "M&M Mani 45g",                "EE.UU.",        "Chocolates", 30, UMBRAL_FIJO, 2.10, f"10/09/{anio+2}"),
        ("KIT01", "Kit Kat 4 Fingers 41.5g",     "Reino Unido",   "Chocolates", 24, UMBRAL_FIJO, 2.80, f"01/12/{anio+1}"),
        ("SNK01", "Snickers 52.7g",              "EE.UU.",        "Chocolates", 36, UMBRAL_FIJO, 2.50, f"20/11/{anio+1}"),
        ("TWX01", "Twix 50g",                    "EE.UU.",        "Chocolates", 28, UMBRAL_FIJO, 2.60, f"05/10/{anio+2}"),
        ("LDT01", "Lindt 70% Cacao 100g",        "Suiza",         "Chocolates", 15, UMBRAL_FIJO, 6.50, f"30/06/{anio+2}"),
        ("FRR01", "Ferrero Rocher x3",           "Italia",        "Chocolates", 20, UMBRAL_FIJO, 5.90, f"15/07/{anio+1}"),
        ("MOR01", "Morrochas 50g",               "Peru",          "Chocolates", 28, UMBRAL_FIJO, 1.70, f"05/10/{anio+2}"),
        ("KND01", "Kinder Bueno 43g",            "Italia",        "Chocolates", 18, UMBRAL_FIJO, 3.10, f"10/04/{anio+2}"),
        ("ORE01", "Oreo Chocolate 119g",          "EE.UU.",        "Chocolates", 40, UMBRAL_FIJO, 3.50, f"01/03/{anio+2}"),
        ("RES01", "Reese's Peanut Butter 42g",   "EE.UU.",        "Chocolates", 22, UMBRAL_FIJO, 3.00, f"14/08/{anio+1}"),
        ("PRC01", "Princesa 30g",                "Peru",          "Chocolates", 30, UMBRAL_FIJO, 1.20, f"10/09/{anio+2}"),
        ("VIC01", "Vizzio Avellanas 90g",        "Peru",          "Chocolates", 20, UMBRAL_FIJO, 4.50, f"15/07/{anio+1}"),
        ("MLK01", "Milka Oreo 100g",             "Alemania",      "Chocolates", 17, UMBRAL_FIJO, 4.80, f"05/05/{anio+2}"),
        ("HRH01", "Hershey's Milk Choc 43g",     "EE.UU.",        "Chocolates", 35, UMBRAL_FIJO, 2.30, f"22/07/{anio+1}"),
        ("RKT01", "Ritter Sport Marzipan 100g",  "Alemania",      "Chocolates", 14, UMBRAL_FIJO, 4.50, f"18/06/{anio+2}"),
        ("SUB01", "Sublime Clasico 30g",         "Peru",          "Chocolates", 48, UMBRAL_FIJO, 1.50, f"15/08/{anio+1}"),      
    

        # ── CARAMELOS (17 productos) ──────────────────────────────────────
        ("BBB02", "Bon Bon Bum Fresa",           "Colombia",      "Caramelos",  15, UMBRAL_FIJO, 0.40, f"20/06/{anio+1}"),
        ("HRS05", "Haribo Gold Bears 80g",       "Alemania",      "Caramelos",  20, UMBRAL_FIJO, 1.80, f"25/06/{anio+1}"),
        ("SKT01", "Skittles Frutas 61g",         "EE.UU.",        "Caramelos",  45, UMBRAL_FIJO, 2.00, f"10/10/{anio+2}"),
        ("HAL01", "Halls Menta",                 "Peru",          "Caramelos",  45, UMBRAL_FIJO, 1.00, f"10/10/{anio+2}"),
        ("MNT01", "Mentos Frutas 38g",           "Paises Bajos",  "Caramelos",  50, UMBRAL_FIJO, 1.20, f"01/08/{anio+2}"),
        ("TCH01", "Trolli Gummy Worms 100g",     "Alemania",      "Caramelos",  27, UMBRAL_FIJO, 2.70, f"14/04/{anio+2}"),
        ("HBB01", "Hubba Bubba Chicle 35g",      "EE.UU.",        "Caramelos",  60, UMBRAL_FIJO, 1.50, f"30/12/{anio+1}"),
        ("AHI01", "Airheads Tropical 60g",       "EE.UU.",        "Caramelos",  33, UMBRAL_FIJO, 1.80, f"08/11/{anio+1}"),
        ("WAR01", "Warheads Extremo Agrio 28g",  "EE.UU.",        "Caramelos",  25, UMBRAL_FIJO, 2.10, f"19/03/{anio+2}"),
        ("PKN01", "Pop Rocks Fresa 9g",          "EE.UU.",        "Caramelos",  70, UMBRAL_FIJO, 0.90, f"05/02/{anio+2}"),
        ("RNG01", "Ring Pop Cereza 14g",         "EE.UU.",        "Caramelos",  40, UMBRAL_FIJO, 1.30, f"22/08/{anio+1}"),
        ("CRB01", "Carambar Caramelo 200g",      "Francia",       "Caramelos",  18, UMBRAL_FIJO, 3.20, f"10/07/{anio+2}"),
        ("TFT01", "Toffifee Avellana 123g",      "Alemania",      "Caramelos",  12, UMBRAL_FIJO, 4.00, f"28/01/{anio+2}"),
        ("MEN01", "Mentos Frutas",               "Peru",          "Caramelos",  38, UMBRAL_FIJO, 1.20, f"25/09/{anio+1}"),
        ("SOF01", "Sour Patch Kids 56g",         "EE.UU.",        "Caramelos",  48, UMBRAL_FIJO, 2.20, f"03/09/{anio+1}"),
        ("GUM01", "Gummy Bears Trolli 200g",     "Alemania",      "Caramelos",  16, UMBRAL_FIJO, 3.80, f"20/10/{anio+2}"),
        ("LKS01", "Lollipop Chupa Chups x3",    "Espana",        "Caramelos",  55, UMBRAL_FIJO, 1.10, f"12/04/{anio+2}"),


        # ── SNACKS (16 productos) ─────────────────────────────────────────
        ("LOT03", "Snack Lotte Coreano",         "Corea del Sur", "Snacks",     50, UMBRAL_FIJO, 3.50, f"01/05/{anio+2}"),
        ("PGS01", "Pringles Original 149g",      "EE.UU.",        "Snacks",     35, UMBRAL_FIJO, 5.80, f"15/11/{anio+1}"),
        ("DRT01", "Doritos Nacho 113g",          "EE.UU.",        "Snacks",     42, UMBRAL_FIJO, 4.50, f"08/08/{anio+2}"),
        ("LYS01", "Lay's Clasico 113g",          "EE.UU.",        "Snacks",     38, UMBRAL_FIJO, 4.20, f"25/07/{anio+1}"),
        ("CHT01", "Cheetos Flamin Hot 80g",      "EE.UU.",        "Snacks",     29, UMBRAL_FIJO, 3.90, f"10/06/{anio+2}"),
        ("PPS01", "Pepitas Tajin Chile 70g",     "Mexico",        "Snacks",     20, UMBRAL_FIJO, 2.80, f"01/01/{anio+2}"),
        ("BFR01", "Bugles Sabor Nacho 85g",      "EE.UU.",        "Snacks",     17, UMBRAL_FIJO, 3.30, f"14/03/{anio+2}"),
        ("RCK01", "Ritz Crackers 200g",          "EE.UU.",        "Snacks",     23, UMBRAL_FIJO, 4.10, f"20/02/{anio+2}"),
        ("PPD01", "Popcorners Sea Salt 142g",    "EE.UU.",        "Snacks",     14, UMBRAL_FIJO, 5.20, f"07/09/{anio+1}"),
        ("KPM01", "Karamucho Picante 100g",      "Corea del Sur", "Snacks",     31, UMBRAL_FIJO, 4.70, f"18/12/{anio+1}"),
        ("TAK01", "Takis Fuego 92g",             "Mexico",        "Snacks",     26, UMBRAL_FIJO, 4.00, f"09/10/{anio+2}"),
        ("ORT01", "Orion O!Gummies 50g",         "Corea del Sur", "Snacks",     19, UMBRAL_FIJO, 3.60, f"24/06/{anio+2}"),
        ("NUT01", "Nut Harvest Mix Frutos 40g",  "EE.UU.",        "Snacks",     11, UMBRAL_FIJO, 4.90, f"30/08/{anio+1}"),
        ("CHI01", "Chizitos 80g",                "Peru",          "Snacks",     50, UMBRAL_FIJO, 2.50, f"01/05/{anio+2}"),
        ("PKT01", "Pocky Fresa 47g",             "Japon",         "Snacks",     37, UMBRAL_FIJO, 2.90, f"17/07/{anio+2}"),
        ("GBT01", "Garudafood Biscuit Relleno",  "Indonesia",     "Snacks",     21, UMBRAL_FIJO, 2.60, f"28/04/{anio+2}"),
        ("CHI01", "Chizitos 80g",                "Peru",          "Snacks",     50, UMBRAL_FIJO, 2.50, f"01/05/{anio+2}"),
    ]
    for d in datos:
        codigos.append(d[0]); nombres.append(d[1]); paises.append(d[2])
        categorias.append(d[3]); stocks.append(d[4]); umbrales.append(d[5])
        precios.append(d[6]); vencimientos.append(d[7])