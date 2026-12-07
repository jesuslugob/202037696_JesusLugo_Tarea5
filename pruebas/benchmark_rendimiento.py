
"""Medición comparativa de búsqueda lineal y búsqueda con set."""

import statistics
import timeit

from modulo_sobrecorriente.deteccion_sobrecorriente import (
    HISTORIAL_CORRIENTE,
    buscar_valor_critico_original,
    buscar_valor_critico_optimizado,
)

VALOR_BUSCADO = 30.2
REPETICIONES = 7
CONSULTAS = 200


def medir_rendimiento():
    """Compara los tiempos de ejecución de ambos algoritmos."""

    tiempos_originales = timeit.repeat(
        lambda: buscar_valor_critico_original(VALOR_BUSCADO),
        number=CONSULTAS,
        repeat=REPETICIONES,
    )

    tiempos_optimizados = timeit.repeat(
        lambda: buscar_valor_critico_optimizado(VALOR_BUSCADO),
        number=CONSULTAS,
        repeat=REPETICIONES,
    )

    tiempo_construccion = timeit.repeat(
        lambda: set(HISTORIAL_CORRIENTE),
        number=CONSULTAS,
        repeat=REPETICIONES,
    )

    promedio_original = (
        statistics.median(tiempos_originales) / CONSULTAS
    )

    promedio_optimizado = (
        statistics.median(tiempos_optimizados) / CONSULTAS
    )

    promedio_construccion = (
        statistics.median(tiempo_construccion) / CONSULTAS
    )

    mejora = promedio_original / promedio_optimizado

    print("\n===== COMPARACION DE RENDIMIENTO =====")
    print(f"Elementos de la lista: {len(HISTORIAL_CORRIENTE)}")
    print(f"Valor consultado: {VALOR_BUSCADO} A")

    print(
        f"\nBusqueda original: "
        f"{promedio_original * 1_000_000:.3f} microsegundos"
    )

    print(
        f"Busqueda optimizada: "
        f"{promedio_optimizado * 1_000_000:.3f} microsegundos"
    )

    print(
        f"Construccion del set: "
        f"{promedio_construccion * 1_000:.3f} milisegundos"
    )

    print(f"\nFactor de aceleracion: {mejora:.2f} veces")

    print("===== FIN DE LA MEDICION =====")


if __name__ == "__main__":
    medir_rendimiento()
