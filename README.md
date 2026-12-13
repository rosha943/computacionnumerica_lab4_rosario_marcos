# Laboratorio 4: Sistema frontal de junio de 2023 en el Maule

**Integrantes:** Rosario Torres y Marcos Hoces  
**Sección:** 2

## Descripción

Se estudian registros de lluvia acumulada en Talca y caudal diario del río Maule durante el sistema frontal de junio de 2023. Se reconstruye un dato perdido con interpolación de Newton, se ajusta el peak de la crecida con Vandermonde y Lagrange, se calculan tasas de variación por diferencias centrales y se estiman volúmenes con reglas de Newton-Cotes.

## Estructura

```text
computacionnumerica_lab4_rosario_marcos/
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
    ├── p1_diferencias_orden4.csv
    ├── p1_diferencias_orden5.csv
    ├── p1_resumen.txt
    ├── p2_resumen.txt
    ├── p3_derivadas.csv
    ├── p3_resumen.txt
    ├── p4_resumen.txt
    ├── p4_volumenes.csv
    ├── p5_resumen.txt
    └── p5_volumenes.csv
```

## Ejecución

Se requiere Python 3.10 o superior. El proyecto usa solo la biblioteca estándar, por lo que `requirements.txt` no contiene dependencias externas.

Desde la carpeta principal:

```powershell
python -m pip install -r requirements.txt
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

## Distribución del trabajo

| Integrante | Aporte principal |
|---|---|
| Marcos Hoces | Implementación de los cinco scripts, transcripción de los datos y primera versión del informe. |
| Rosario Torres | Revisión de la pauta, corrección del README y de `requirements.txt`, tablas de volúmenes, apartado de prompts y verificación de que los scripts reproducen `results/`. |

## Herramientas de IA

- **OpenCode (modelo Big Pickle):** revisión de la estructura del repositorio, la redacción del informe y los comandos de publicación. El detalle de los prompts y su verificación está en `informe.md`.

## Fuentes

Los datos, la superficie de Talca y la capacidad del embalse Colbún corresponden a los antecedentes entregados en la evaluación.
