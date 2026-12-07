
"""Simulación académica de gestión de voltaje para baterías."""

from dataclasses import dataclass


@dataclass
class ResultadoVoltaje:
    voltaje: float
    estado: str
    accion: str
    monitoreo_activo: bool


def evaluar_voltaje(voltaje: float) -> ResultadoVoltaje:
    """Evalúa el voltaje según los umbrales del escenario."""

    if voltaje > 30.0:
        return ResultadoVoltaje(
            voltaje, "sobretension_critica",
            "Abrir circuito y detener monitoreo", False
        )

    if voltaje < 21.0:
        return ResultadoVoltaje(
            voltaje, "baja_tension",
            "Desconectar carga no prioritaria", True
        )

    if voltaje <= 27.5:
        return ResultadoVoltaje(
            voltaje, "flotacion_segura",
            "Mantener operación en flotación", True
        )

    return ResultadoVoltaje(
        voltaje, "banco_saturado",
        "Activar disipador térmico", True
    )


def ejecutar_simulacion(lecturas: list[float]):
    """Procesa una secuencia de lecturas simuladas."""

    resultados = []
    monitoreo_activo = True

    for voltaje in lecturas:
        if not monitoreo_activo:
            break

        resultado = evaluar_voltaje(voltaje)
        resultados.append(resultado)
        monitoreo_activo = resultado.monitoreo_activo

    return resultados


def mostrar_resultados(lecturas: list[float]):
    """Muestra los resultados de la simulación."""

    for resultado in ejecutar_simulacion(lecturas):
        print(
            f"{resultado.voltaje:.1f} V | "
            f"{resultado.estado} | {resultado.accion}"
        )


if __name__ == "__main__":
    mostrar_resultados([20.0, 24.0, 28.0, 31.0])
