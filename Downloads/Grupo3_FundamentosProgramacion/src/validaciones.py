# =============================================================
# validaciones.py
# Módulo de validación de entradas del sistema
# Curso: Fundamentos de Programación - CIIN1205P
# =============================================================

import datetime
import math

# Categorías válidas del sistema
CATEGORIAS_VALIDAS = ["1", "2", "3"]

# Año máximo permitido para fechas de vencimiento (realista)
ANIO_MAX = datetime.datetime.now().year + 10
PRECIO_MAX = 10000.0   # precio máximo realista en soles
STOCK_MAX  = 10000     # stock máximo realista por producto


# =============================================================
# FUNCIÓN: validar_codigo
# Reglas: letras y números, debe iniciar con letra,
# mínimo 3 y máximo 10 caracteres
# =============================================================
def validar_codigo(codigo):
    if len(codigo) < 3 or len(codigo) > 10:
        return False, "El código debe tener entre 3 y 10 caracteres."
    if not codigo[0].isalpha():
        return False, "El código debe iniciar con una letra (ej. JET01)."
    tiene_letra  = False
    tiene_numero = False
    for c in codigo:
        if not (c.isalpha() or c.isdigit()):
            return False, f"El código solo puede contener letras y números, sin caracteres especiales ('{c}' no permitido)."
        if c.isalpha():
            tiene_letra = True
        if c.isdigit():
            tiene_numero = True
    if not (tiene_letra and tiene_numero):
        return False, "El código debe contener al menos una letra y un número (ej. JET01)."
    return True, ""


# =============================================================
# FUNCIÓN: validar_nombre
# Permite letras, números, espacios y caracteres como
# &, %, (, ), ., - para nombres como "M&M Maní 45g"
# =============================================================
def validar_nombre(texto):
    PERMITIDOS = set("abcdefghijklmnopqrstuvwxyzáéíóúüñABCDEFGHIJKLMNOPQRSTUVWXYZÁÉÍÓÚÜÑ0123456789 &%().-_+'°")
    if len(texto.strip()) < 3:
        return False, "El nombre debe tener mínimo 3 caracteres."
    for c in texto:
        if c not in PERMITIDOS:
            return False, f"El nombre contiene un carácter no permitido: '{c}'."
    return True, ""


# =============================================================
# FUNCIÓN: validar_pais
# Permite letras, espacios, puntos y guiones
# para casos como EE.UU., U.S.A., Corea del Sur
# =============================================================
def validar_pais(pais):
    PERMITIDOS = set("abcdefghijklmnopqrstuvwxyzáéíóúüñABCDEFGHIJKLMNOPQRSTUVWXYZÁÉÍÓÚÜÑ .-")
    if len(pais.strip()) < 2:
        return False, "El país debe tener mínimo 2 caracteres."
    for c in pais:
        if c not in PERMITIDOS:
            return False, f"El país contiene un carácter no permitido: '{c}'."
    return True, ""


# =============================================================
# FUNCIÓN: validar_categoria
# Menú numérico: 1=Chocolates, 2=Caramelos, 3=Snacks
# =============================================================
def validar_categoria(opcion):
    return opcion.strip() in CATEGORIAS_VALIDAS


def obtener_categoria(opcion):
    mapa = {"1": "Chocolates", "2": "Caramelos", "3": "Snacks"}
    return mapa.get(opcion.strip(), "")


# =============================================================
# FUNCIÓN: validar_stock
# Entero mayor a STOCK_MINIMO y menor a STOCK_MAX
# =============================================================
def validar_stock(valor, stock_minimo):
    try:
        s = int(valor)
        if s <= stock_minimo:
            return False, f"El stock inicial debe ser mayor a {stock_minimo} unidades."
        if s > STOCK_MAX:
            return False, f"El stock no puede superar {STOCK_MAX} unidades. Verifique el valor."
        return True, s
    except ValueError:
        return False, "Ingrese un número entero válido."


# =============================================================
# FUNCIÓN: validar_precio
# Real mayor a 0, menor a PRECIO_MAX y finito
# =============================================================
def validar_precio(valor):
    try:
        p = float(valor)
        if not math.isfinite(p):
            return False, "El precio ingresado no es un número válido."
        if p <= 0:
            return False, "El precio debe ser mayor a 0."
        if p > PRECIO_MAX:
            return False, f"El precio no puede superar S/ {PRECIO_MAX:.2f}. Verifique el valor."
        return True, p
    except ValueError:
        return False, "Ingrese un número válido (ej. 1.50)."


# =============================================================
# FUNCIÓN: validar_fecha
# Formato DD/MM/AAAA, fecha real en calendario,
# no mayor a ANIO_MAX años en el futuro y futura
# =============================================================
def validar_fecha(fecha_str, debe_ser_futura=True):
    try:
        partes = fecha_str.strip().split("/")
        if len(partes) != 3 or not all(p.isdigit() for p in partes):
            return False, "Formato incorrecto. Use DD/MM/AAAA con números (ej. 31/12/2026)."
        dia, mes, anio = int(partes[0]), int(partes[1]), int(partes[2])
        if anio > ANIO_MAX:
            return False, f"El año no puede superar {ANIO_MAX}. Ingrese una fecha realista."
        fecha = datetime.datetime(anio, mes, dia)
        if debe_ser_futura and fecha <= datetime.datetime.now():
            return False, "La fecha de vencimiento debe ser una fecha futura."
        return True, fecha
    except ValueError:
        return False, "Fecha inválida (ej. 31/02/2026 no existe). Verifique día, mes y año."


# =============================================================
# FUNCIÓN: calcular_dias_vencimiento
# Devuelve días restantes (negativo = ya venció)
# =============================================================
def calcular_dias_vencimiento(fecha_str):
    try:
        partes = fecha_str.strip().split("/")
        dia, mes, anio = int(partes[0]), int(partes[1]), int(partes[2])
        fecha_venc = datetime.datetime(anio, mes, dia)
        hoy = datetime.datetime.now()
        return (fecha_venc - hoy).days
    except (ValueError, IndexError):
        return None


# =============================================================
# FUNCIÓN: validar_codigo_busqueda
# Valida formato antes de buscar (diferencia código
# inválido de código no encontrado)
# =============================================================
def validar_codigo_busqueda(codigo):
    if not codigo:
        return False, "El código no puede estar vacío."
    for c in codigo:
        if not (c.isalpha() or c.isdigit()):
            return False, f"Código inválido: contiene el carácter '{c}'. Solo letras y números."
    return True, ""
