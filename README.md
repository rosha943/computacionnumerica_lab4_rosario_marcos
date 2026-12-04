# Laboratorio 4: Sistema frontal de junio de 2023 en el Maule

**Integrantes:** Marcos Hoces y Rosario Torres
**Sección:** 2

## Descripción

Se estudian registros de lluvia acumulada en Talca y caudal diario del río Maule. Se aplican interpolación de Newton, Vandermonde, Lagrange, diferenciación numérica e integración de Newton-Cotes.

## Estructura

```text
computacionnumerica_lab4_marcoshocesrosariotorres/
├── README.md
├── informe.md
├── requirements.txt
├── .gitignore
├── data/
│   ├── lluvia_talca.csv
│   └── caudal_maule.csv
├── src/
│   ├── p1_newton.py
│   ├── p2_vandermonde_lagrange.py
│   ├── p3_derivacion.py
│   ├── p4_integracion.py
│   └── p5_volumenes.py
└── results/
```

## Ejecución

Se requiere Python 3.10 o superior. No se utilizan dependencias externas.

Desde la carpeta principal:

```powershell
python src/p1_newton.py
python src/p2_vandermonde_lagrange.py
python src/p3_derivacion.py
python src/p4_integracion.py
python src/p5_volumenes.py
```

Cada script muestra sus resultados y actualiza los archivos correspondientes en `results/`.

## Datos

`lluvia_talca.csv` contiene la lluvia acumulada en milímetros. El dato de `t = 48 h` se deja vacío porque corresponde al registro perdido; también se incluyen los datos adicionales de `t = 77 h` y `t = 79 h`.

`caudal_maule.csv` contiene el caudal medio diario en metros cúbicos por segundo, con `t = 0` correspondiente al 22 de junio de 2023.

## Fuentes

Los datos, la superficie de Talca y la capacidad del embalse Colbún corresponden a los antecedentes entregados en la evaluación.
