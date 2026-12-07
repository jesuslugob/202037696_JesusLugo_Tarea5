"""Menú principal del proyecto individual de Lenguajes Interpretados."""

from modulo_ina219.control_voltaje import mostrar_resultados
from modulo_phocos.consulta_mppt import consultar_interactivo
from modulo_sobrecorriente.deteccion_sobrecorriente import mostrar_resultado


def mostrar_menu() -> None:
    """Presenta y controla el menú principal."""
    while True:
        print("\n" + "=" * 58)
        print("PROYECTO INTEGRADO – LENGUAJES INTERPRETADOS")
        print("Estudiante: Jesús David Lugo Bertel | Código: 202037696")
        print("=" * 58)
        print("1. Simulación de voltaje INA219")
        print("2. Consulta de registros Phocos MPPT")
        print("3. Detección de sobrecorriente")
        print("0. Salir")

        opcion = input("Seleccione una opción: ").strip()

        if opcion == "1":
            print("\nSimulación INA219")
            mostrar_resultados([20.0, 24.0, 28.0, 31.0])
        elif opcion == "2":
            consultar_interactivo()
        elif opcion == "3":
            valor = input("Ingrese el valor de corriente a consultar: ")
            try:
                mostrar_resultado(float(valor))
            except ValueError:
                print("Entrada inválida. Ingrese un número.")
        elif opcion == "0":
            print("Programa finalizado.")
            break
        else:
            print("Opción no válida. Intente nuevamente.")


if __name__ == "__main__":
    mostrar_menu()
