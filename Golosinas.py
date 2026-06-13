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