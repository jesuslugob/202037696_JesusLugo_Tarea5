# Proyecto individual – Tarea 5
## Curso Lenguajes Interpretados – UNAD

**Estudiante:** Jesús David Lugo Bertel  
**Código:** 202037696  
**Repositorio:** `202037696_JesusLugo_Tarea5`

## Descripción
Este repositorio reúne tres módulos desarrollados en las actividades anteriores del curso:
1. **INA219:** simulación de la lógica de protección para un banco de baterías de 24 V.
2. **Phocos MPPT:** consulta de registros técnicos organizados en un diccionario anidado.
3. **Sobrecorriente:** consulta de lecturas históricas y comparación entre búsqueda lineal y búsqueda mediante `set`.

Los módulos son independientes: representan escenarios académicos distintos y no un único dispositivo físico integrado.

## Estructura
```text
202037696_JesusLugo_Tarea5/
├── README.md
├── main.py
├── requirements.txt
├── modulo_ina219/
│   └── control_voltaje.py
├── modulo_phocos/
│   └── consulta_mppt.py
├── modulo_sobrecorriente/
│   └── deteccion_sobrecorriente.py
└── pruebas/
    └── test_modulos.py
```

## Requisitos y ejecución
- Python 3.10 o superior.
- No se requieren paquetes externos.

Ejecutar desde la carpeta raíz:

```bash
python main.py
```

Ejecutar las pruebas:

```bash
python -m unittest discover -s pruebas -v
```

## Resultados de rendimiento documentados en la Tarea 4
Las mediciones reportadas en el documento de la Tarea 4 fueron:
- Búsqueda original: **1,08 ms ± 13,7 µs**.
- Consulta optimizada (conjunto ya construido): **140 ns ± 15,1 ns**.
- Construcción del conjunto: **880 µs ± 61,5 µs**.

La comparación de consulta no incluye el costo de construcción del conjunto. Estas cifras son resultados históricos del documento de la Tarea 4 y no mediciones nuevas realizadas en todos los equipos.

## Alcance y precauciones técnicas
- El módulo INA219 reproduce umbrales definidos para el escenario académico. El documento de la Tarea 2 advierte que el INA219 tiene un rango de tensión de bus de 0 a 26 V; los umbrales académicos de 27,5 V y 30 V requieren una arquitectura de medición y protección adecuada. Este programa no controla hardware real.
- Los valores del diccionario Phocos se conservan del escenario académico. Sus unidades y correspondencia con un modelo específico deben confirmarse en el datasheet del equipo asignado.
- El módulo de sobrecorriente trabaja con datos simulados, no con mediciones de una subestación real.

## Responsabilidades en el desarrollo individual
- Líder de integración: Jesús David Lugo Bertel.
- Auditor PEP 8: Jesús David Lugo Bertel.
- Redactor técnico: Jesús David Lugo Bertel.
- Revisor de calidad: Jesús David Lugo Bertel.

## Estado de la entrega
Este repositorio constituye la base técnica del proyecto. La autorización para modalidad individual, las evidencias del foro, los commits y la coevaluación deben incorporarse según las indicaciones del tutor y la guía de la Tarea 5.
