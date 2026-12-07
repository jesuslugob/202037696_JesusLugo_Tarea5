
"""Pruebas unitarias de los tres módulos del proyecto."""

import unittest

from modulo_ina219.control_voltaje import (
    evaluar_voltaje,
    ejecutar_simulacion,
)

from modulo_phocos.consulta_mppt import buscar_registro

from modulo_sobrecorriente.deteccion_sobrecorriente import (
    buscar_valor_critico_original,
    buscar_valor_critico_optimizado,
)


class PruebasINA219(unittest.TestCase):

    def test_baja_tension(self):
        self.assertEqual(
            evaluar_voltaje(20).estado,
            "baja_tension"
        )

    def test_flotacion(self):
        self.assertEqual(
            evaluar_voltaje(24).estado,
            "flotacion_segura"
        )

    def test_saturacion(self):
        self.assertEqual(
            evaluar_voltaje(28).estado,
            "banco_saturado"
        )

    def test_sobretension_critica(self):
        resultado = evaluar_voltaje(31)
        self.assertFalse(resultado.monitoreo_activo)

    def test_detencion_del_monitoreo(self):
        resultados = ejecutar_simulacion([24, 31, 24])
        self.assertEqual(len(resultados), 2)


class PruebasPhocos(unittest.TestCase):

    def test_registro_pv_array(self):
        resultado = buscar_registro("0x10")
        self.assertEqual(
            resultado[1]["hardware_source"],
            "PV_ARRAY"
        )

    def test_registro_battery(self):
        resultado = buscar_registro("BATTERY")
        self.assertEqual(resultado[0], "0x11")

    def test_registro_inexistente(self):
        self.assertIsNone(buscar_registro("0x99"))


class PruebasSobrecorriente(unittest.TestCase):

    def test_alerta_critica(self):
        self.assertEqual(
            buscar_valor_critico_optimizado(30.2),
            (True, True)
        )

    def test_lectura_no_critica(self):
        self.assertEqual(
            buscar_valor_critico_optimizado(12.8),
            (True, False)
        )

    def test_lectura_inexistente(self):
        self.assertEqual(
            buscar_valor_critico_optimizado(99.9),
            (False, False)
        )

    def test_equivalencia_algoritmos(self):
        valores = [30.2, 12.8, 99.9]

        for valor in valores:
            self.assertEqual(
                buscar_valor_critico_original(valor),
                buscar_valor_critico_optimizado(valor)
            )


if __name__ == "__main__":
    unittest.main()
