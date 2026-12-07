
"""Programa principal del proyecto integrado UNAD."""

from modulo_ina219.control_voltaje import mostrar_resultados
from modulo_phocos.consulta_mppt import consultar_mppt
from modulo_sobrecorriente.deteccion_sobrecorriente import (
    mostrar_resultado,
)


def mostrar_menu():
    """Presenta el menú principal del proyecto."""

    while True:
        print("\n" + "=" * 55)
        print("PROYECTO INTEGRADO - LENGUAJES INTERPRETADOS")
        print("Estudiante: Jesus David Lugo Bertel")
        print("Código: 202037696")
        print("=" * 55)

        print("1. Gestion de voltaje INA219")
        print("2. Consulta de registros Phocos MPPT")
        print("3. Deteccion de sobrecorriente")
        print("0. Salir")

        opcion = input("\nSeleccione una opcion: ").strip()

        if opcion == "1":
            print("\n--- MODULO INA219 ---")
            lecturas = [20.0, 24.0, 28.0, 31.0]
            mostrar_resultados(lecturas)

        elif opcion == "2":
            print("\n--- MODULO PHOCOS MPPT ---")
            consultar_mppt()

        elif opcion == "3":
            print("\n--- MODULO SOBRECORRIENTE ---")

            try:
                valor = float(
                    input("Ingrese el valor de corriente: ")
                )
                mostrar_resultado(valor)

            except ValueError:
                print("Error: debe ingresar un valor numerico.")

        elif opcion == "0":
            print("\nPrograma finalizado.")
            break

        else:
            print("\nOpcion no valida. Intente nuevamente.")


if __name__ == "__main__":
    mostrar_menu()
