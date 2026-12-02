# Fase 5 - Evaluación Final POA: Control de Inventario y Reabastecimiento

Solución desarrollada en **Python** para el **Problema 3** del Banco de Problemas de la Fase 5 del curso **Fundamentos de Programación (213022)** de la **Universidad Nacional Abierta y a Distancia (UNAD)**.

## Descripción del Problema
A partir de una matriz que almacena la información de inventario con el formato `[Código del artículo, Nombre del artículo, Stock actual, Stock mínimo requerido]`, la herramienta evalúa qué artículos necesitan ser reabastecidos y calcula la cantidad exacta a solicitar:
- Si `stock_actual < stock_minimo`: solicita `stock_minimo - stock_actual`.
- Si `stock_actual >= stock_minimo`: solicita `0`.

## Características de la Solución
- **Diseño modular:** separación de lógica en funciones (`calcular_cantidad_pedir` y `mostrar_reporte_reabastecimiento`).
- **Validación de datos:** control de errores con `try-except` para evitar fallos ante entradas no numéricas o valores negativos.
- **Carga flexible:** permite evaluar una matriz base predefinida o agregar nuevos artículos por teclado.

## Requisitos y Ejecución
1. Tener instalado **Python 3.10** o superior.
2. Clonar este repositorio o descargar el archivo `.py`.
3. Ejecutar desde la terminal:
   ```bash
   python main.py
