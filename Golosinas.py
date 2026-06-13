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
