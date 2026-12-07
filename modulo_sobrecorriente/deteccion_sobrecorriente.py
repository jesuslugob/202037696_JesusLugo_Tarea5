
"""Detección académica de valores críticos de corriente."""

HISTORIAL_CORRIENTE = [
    1.5, 2.0, 12.8, 4.5, 30.2, 1.1
] * 5000

UMBRAL_CORRIENTE = 25.0

# Se construye una sola vez para optimizar las consultas.
LECTURAS_CRITICAS = set(HISTORIAL_CORRIENTE)


def buscar_valor_critico_original(valor):
    """Reproduce la búsqueda lineal del código original."""

    existe = False

    for lectura in HISTORIAL_CORRIENTE:
        if lectura == valor:
            existe = True

    alerta = existe and valor > UMBRAL_CORRIENTE

    return existe, alerta


def buscar_valor_critico_optimizado(valor):
    """Busca mediante un conjunto con pertenencia promedio O(1)."""

    existe = valor in LECTURAS_CRITICAS

    alerta = existe and valor > UMBRAL_CORRIENTE

    return existe, alerta


def mostrar_resultado(valor):
    """Presenta el resultado de la consulta."""

    existe, alerta = buscar_valor_critico_optimizado(valor)

    if alerta:
        print(
            "ALERTA DE SOBRECORRIENTE: "
            "EL VALOR SUPERA LOS LIMITES"
        )

    elif existe:
        print(
            "La lectura existe, pero no supera "
            "el umbral critico."
        )

    else:
        print("La lectura no existe en el historial.")

    print(f"¿Se encontro el valor?: {existe}")


if __name__ == "__main__":

    mostrar_resultado(30.2)
    mostrar_resultado(12.8)
    mostrar_resultado(99.9)
