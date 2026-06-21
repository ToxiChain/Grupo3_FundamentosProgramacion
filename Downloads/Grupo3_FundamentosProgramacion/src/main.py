# =============================================================
# main.py
# Punto de entrada del sistema de inventario
# =============================================================

import database as db
import exportaciones as exp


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


def main():
    print("\n  Bienvenido al Sistema de Inventario - Delicias del Mundo")
    db.cargar_inventario()

    continuar = True
    while continuar:
        mostrar_menu()

        while True:
            try:
                opcion = int(input("  Seleccione una opción (1-7): "))
                if 1 <= opcion <= 7:
                    break
                print("  [ERROR] Opción inválida. Ingrese un número entre 1 y 7.")
            except ValueError:
                print("  [ERROR] Ingrese un número entero válido.")

        if   opcion == 1: exp.registrar_producto()
        elif opcion == 2: exp.consultar_stock()
        elif opcion == 3: exp.alertar_vencimientos()
        elif opcion == 4: exp.registrar_venta()
        elif opcion == 5: exp.reponer_stock()
        elif opcion == 6: exp.generar_reporte()
        elif opcion == 7:
            db.guardar_inventario()
            print("\n  Sistema cerrado. Hasta pronto!")
            continuar = False


if __name__ == "__main__":
    main()
