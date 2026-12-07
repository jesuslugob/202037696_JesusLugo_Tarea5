
"""Consulta de registros académicos del controlador Phocos MPPT."""

mppt_phocos = {
    "0x10": {
        "hardware_source": "PV_ARRAY",
        "max_safe_value": 150.0,
        "system_flag": True
    },
    "0x11": {
        "hardware_source": "BATTERY",
        "max_safe_value": 60.0,
        "system_flag": True
    },
    "0x15": {
        "hardware_source": "LOAD_RELAY",
        "max_safe_value": 20.0,
        "system_flag": False
    }
}

MAX_INTENTOS = 3


def buscar_registro(consulta):
    """Busca un registro por dirección o hardware_source."""

    consulta = consulta.strip()

    if consulta.lower().startswith("0x"):
        clave = "0x" + consulta[2:].upper()
    else:
        clave = consulta.upper()

    registro = mppt_phocos.get(clave)

    if registro is not None:
        return clave, registro

    for direccion, datos in mppt_phocos.items():
        if datos.get("hardware_source", "").upper() == clave:
            return direccion, datos

    return None


def consultar_mppt():
    """Permite realizar hasta tres consultas."""

    print("Consulta del mapa Phocos MPPT")
    print("Busca por dirección o hardware_source.")
    print("Escribe salir para terminar.")

    for intento in range(1, MAX_INTENTOS + 1):

        consulta = input(
            f"\nConsulta {intento}/{MAX_INTENTOS}: "
        ).strip()

        if consulta.lower() == "salir":
            print("Programa finalizado.")
            break

        resultado = buscar_registro(consulta)

        if resultado is None:
            print("No se encontró el registro.")
            continue

        direccion, registro = resultado

        print(f"\nRegistro {direccion}")

        for campo in (
            "hardware_source",
            "max_safe_value",
            "system_flag"
        ):
            print(
                f"{campo}: "
                f"{registro.get(campo, 'No disponible')}"
            )

    print("\nFin de las consultas.")


if __name__ == "__main__":
    consultar_mppt()
