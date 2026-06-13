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
