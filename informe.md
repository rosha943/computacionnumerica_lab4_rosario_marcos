# Informe: Laboratorio 4

**Integrantes:** Rosario Torres y Marcos Hoces  
**Sección:** 2

## Datos y unidades

La lluvia acumulada `P(t)` se expresa en mm y el tiempo en horas. El caudal `Q(t)` se expresa en m³/s y el tiempo en días. Se usa:

\[
1\ \mathrm{día}=86400\ \mathrm{s},\qquad
232\ \mathrm{km^2}=232000000\ \mathrm{m^2}.
\]

## Pregunta 1: Recuperar el dato perdido

Se usan los nodos:

\[
S=\{39,42,45,51,54\}\ \mathrm{h}
\]

con valores:

\[
P=\{74.4,77.1,78.4,90.6,96.8\}\ \mathrm{mm}.
\]

### 1.1 Tabla de diferencias divididas

| \(x_i\) [h] | \(P[x_i]\) [mm] | Orden 1 | Orden 2 | Orden 3 | Orden 4 |
|---:|---:|---:|---:|---:|---:|
| 39 | 74.4000 | 0.9000 | -0.0778 | 0.0213 | -0.0024 |
| 42 | 77.1000 | 0.4333 | 0.1778 | -0.0145 | |
| 45 | 78.4000 | 2.0333 | 0.0037 | | |
| 51 | 90.6000 | 2.0667 | | | |
| 54 | 96.8000 | | | | |

Las diferencias de orden 4 son pequeñas frente a las de orden 1, lo que indica que un polinomio de grado 4 representa razonablemente los cinco nodos. Como los nodos no son equiespaciados, cada diferencia dividida se calcula con:

\[
f[x_i,\ldots,x_{i+k}]
 =\frac{f[x_{i+1},\ldots,x_{i+k}]-f[x_i,\ldots,x_{i+k-1}]}
 {x_{i+k}-x_i}.
\]

### 1.2 Estimación de \(P(48)\)

El punto \(t=48\) está a 9 h de \(x_0=39\) y a 6 h de \(x_4=54\), por lo que se usa la forma regresiva:

\[
\begin{aligned}
N_4(t)={}&96.8
+2.0666667(t-54)\\
&+0.0037037(t-54)(t-51)\\
&-0.0145062(t-54)(t-51)(t-45)\\
&-0.0023868(t-54)(t-51)(t-45)(t-42).
\end{aligned}
\]

Reemplazando \(t=48\):

\[
\begin{aligned}
N_4(48)={}&96.8+2.0666667(-6)
+0.0037037(-6)(-3)\\
&-0.0145062(-6)(-3)(3)\\
&-0.0023868(-6)(-3)(3)(6)\\
={}&82.9100\ \mathrm{mm}.
\end{aligned}
\]

Por tanto:

\[
\boxed{P(48)\approx82.9100\ \mathrm{mm}}.
\]

La forma progresiva construida desde \(x_0=39\) entrega el mismo valor, porque ambas expresiones representan el mismo polinomio interpolante de grado 4. Las diferencias solo aparecerían por redondear durante el cálculo.

### 1.3 Estimación del error

Agregando \(x_5=57\), la diferencia dividida de orden 5 es:

\[
f[x_0,\ldots,x_5]=0.0001714678\ \mathrm{mm/h^5}.
\]

El término de error estimado es:

\[
\begin{aligned}
E(48)&=f[x_0,\ldots,x_5]
(48-39)(48-42)(48-45)\\
&\qquad(48-51)(48-54)\\
&=0.0001714678(9)(6)(3)(-3)(-6)\\
&=\boxed{0.5000\ \mathrm{mm}}.
\end{aligned}
\]

### 1.4 Comparación con el valor real

El valor recuperado fue \(P(48)=82.4000\ \mathrm{mm}\). El error firmado real, definido como valor real menos valor estimado, es:

\[
e=82.4000-82.9100=-0.5100\ \mathrm{mm}.
\]

El error absoluto es:

\[
|e|=0.5100\ \mathrm{mm}.
\]

El error relativo es:

\[
\frac{|e|}{82.4000}=0.0062=0.6189\%.
\]

El error estimado tiene magnitud \(0.5000\ \mathrm{mm}\), cercana a \(0.5100\ \mathrm{mm}\), pero su signo es opuesto: el estimado indica una corrección positiva y el error real firmado es negativo. La fórmula supone una función suficientemente suave, con derivadas de orden alto continuas en el intervalo. Una lluvia acumulada puede presentar cambios bruscos de intensidad, por lo que esa hipótesis no se cumple completamente.

## Pregunta 2: Peak de la crecida

Se usan:

| \(t\) [días] | 0 | 1 | 2 | 3 |
|---:|---:|---:|---:|---:|
| \(Q(t)\) [m³/s] | 1072.9900 | 3442.5000 | 5481.7700 | 5210.9500 |

### 2.1 Sistema de Vandermonde

Para \(P_3(t)=a_3t^3+a_2t^2+a_1t+a_0\):

\[
\begin{bmatrix}
0&0&0&1\\
1&1&1&1\\
8&4&2&1\\
27&9&3&1
\end{bmatrix}
\begin{bmatrix}a_3\\a_2\\a_1\\a_0\end{bmatrix}
=
\begin{bmatrix}
1072.99\\3442.50\\5481.77\\5210.95
\end{bmatrix}.
\]

La solución es:

\[
\boxed{
P_3(t)=-329.9750t^3+824.8050t^2+1874.6800t+1072.9900
}.
\]

El coeficiente cúbico negativo indica que el polinomio crece, alcanza un máximo y luego comienza a decrecer, comportamiento coherente con la crecida y el descenso observados.

### 2.2 Forma de Lagrange

\[
\begin{aligned}
P_3(t)={}&1072.99\frac{-(t-1)(t-2)(t-3)}{6}\\
&+3442.50\frac{t(t-2)(t-3)}{2}\\
&-5481.77\frac{t(t-1)(t-3)}{2}\\
&+5210.95\frac{t(t-1)(t-2)}{6}.
\end{aligned}
\]

En \(t=2.5\), ambas formas entregan:

\[
\boxed{P_3(2.5)=5758.8619\ \mathrm{m^3/s}}.
\]

### 2.3 Peak con el polinomio cúbico

\[
P_3'(t)=-989.9250t^2+1649.6100t+1874.6800.
\]

Resolviendo \(P_3'(t)=0\):

\[
t=-0.7755,\qquad t=2.4419.
\]

La raíz físicamente válida está dentro de \([0,3]\):

\[
\boxed{t^*=2.4419\ \mathrm{días}}.
\]

El caudal máximo estimado es:

\[
\boxed{P_3(t^*)=5764.2986\ \mathrm{m^3/s}}.
\]

El instante corresponde aproximadamente al 24 de junio a las 10:36 h.

### 2.4 Peak con el polinomio cuadrático

Con los nodos \(t=1,2,3\):

\[
P_2(t)=-1155.0450t^2+5504.4050t-906.8600.
\]

\[
P_2'(t)=-2310.0900t+5504.4050.
\]

Por tanto:

\[
t^*=\frac{5504.4050}{2310.0900}=2.3828\ \mathrm{días},
\]

\[
\boxed{P_2(t^*)=5650.9958\ \mathrm{m^3/s}}.
\]

Este instante corresponde aproximadamente al 24 de junio a las 09:11 h. Ambos cálculos son interpolaciones, porque las raíces están dentro de los intervalos usados: \([0,3]\) para el polinomio cúbico y \([1,3]\) para el cuadrático. El cúbico estima un peak 113.3027 m³/s mayor y aproximadamente 1 h 25 min más tarde.

## Pregunta 3: Tasas de variación

Para datos con separación \(h\), se usa:

\[
P'(t)\approx\frac{P(t+h)-P(t-h)}{2h}.
\]

### 3.1 Intensidad de lluvia con \(h=3\ \mathrm{h}\)

| \(t\) [h] | Reemplazo | \(P'(t)\) [mm/h] |
|---:|---|---:|
| 6 | \((P(9)-P(3))/(2\cdot3)=(23.6-1.4)/6\) | 3.7000 |
| 18 | \((P(21)-P(15))/6=(53.0-36.7)/6\) | 2.7167 |
| 30 | \((P(33)-P(27))/6=(70.7-55.8)/6\) | 2.4833 |
| 54 | \((P(57)-P(51))/6=(102.2-90.6)/6\) | 1.9333 |
| 78 | \((P(81)-P(75))/6=(149.7-122.7)/6\) | 4.5000 |

La mayor intensidad de esta tabla ocurre en \(t=78\ \mathrm{h}\), es decir, el 25 de junio a las 06:00 h.

### 3.2 Comparación de pasos en \(t=78\)

Con \(h=1\ \mathrm{h}\):

\[
P'(78)\approx\frac{P(79)-P(77)}{2}
=\frac{148.7-141.5}{2}
=\boxed{3.6000\ \mathrm{mm/h}}.
\]

Con \(h=3\ \mathrm{h}\) se obtuvo \(4.5000\ \mathrm{mm/h}\). El valor con \(h=1\ \mathrm{h}\) representa mejor la intensidad a las 06:00 h porque usa las mediciones horarias inmediatamente anterior y posterior, mientras que \(h=3\) promedia una ventana más amplia y mezcla el aumento rápido con valores más alejados.

### 3.3 Conversión a volumen por hora

La mayor intensidad de la tabla es \(4.5000\ \mathrm{mm/h}\). Como \(1\ \mathrm{mm}=0.001\ \mathrm{m}\):

\[
V_h=4.5000\frac{\mathrm{mm}}{\mathrm{h}}
\cdot0.001\frac{\mathrm{m}}{\mathrm{mm}}
\cdot232000000\ \mathrm{m^2}.
\]

\[
\boxed{V_h=1044000.0000\ \mathrm{m^3/h}}.
\]

Ese volumen horario equivale a poco más de un millón de metros cúbicos cayendo sobre la comuna en una sola hora, lo que explica la magnitud de la escorrentía observada.

### 3.4 Tasa de variación del caudal

Se usa \(h=1\) día:

\[
Q'(t)\approx\frac{Q(t+1)-Q(t-1)}{2}.
\]

| \(t\) [días] | Reemplazo | \(Q'(t)\) [(m³/s)/día] |
|---:|---|---:|
| 1 | \((5481.77-1072.99)/2\) | 2204.3900 |
| 2 | \((5210.95-3442.50)/2\) | 884.2250 |
| 3 | \((3530.83-5481.77)/2\) | -975.4700 |
| 4 | \((2414.46-5210.95)/2\) | -1398.2450 |
| 5 | \((1980.53-3530.83)/2\) | -775.1500 |
| 6 | \((1658.59-2414.46)/2\) | -377.9350 |
| 7 | \((1457.81-1980.53)/2\) | -261.3600 |

El río subió más rápido en \(t=1\), correspondiente al 23 de junio, con \(2204.3900\ (\mathrm{m^3/s})/\mathrm{día}\). Bajó más rápido en \(t=4\), correspondiente al 26 de junio, con \(-1398.2450\ (\mathrm{m^3/s})/\mathrm{día}\). El cambio de signo se observa entre \(t=2\) y \(t=3\), es decir, entre el 24 y el 25 de junio. Esto concuerda con el peak interpolado de la Pregunta 2, ubicado cerca de \(t=2.4\).

## Pregunta 4: Integración del caudal

Se integran los 13 valores entre \(t=0\) y \(t=12\), con \(h=1\) día. Luego se multiplica por \(86400\ \mathrm{s/día}\).

### 4.1 Regla del trapecio

\[
I_T=1\left[\frac{Q_0+Q_{12}}{2}+\sum_{i=1}^{11}Q_i\right]
=30697.3950\ (\mathrm{m^3/s})\mathrm{día}.
\]

\[
\boxed{V_T=2652.2549\ \mathrm{Mm^3}}.
\]

### 4.2 Regla de Simpson \(1/3\)

Se aplican seis bloques de dos tramos:

\[
I_S=\sum_{i=0,2,\ldots,10}
\frac{1}{3}\left(Q_i+4Q_{i+1}+Q_{i+2}\right)
=30857.9767\ (\mathrm{m^3/s})\mathrm{día}.
\]

\[
\boxed{V_S=2666.1292\ \mathrm{Mm^3}}.
\]

### 4.3 Regla de Simpson \(3/8\)

Se aplican cuatro bloques de tres tramos:

\[
I_{3/8}=\sum_{i=0,3,6,9}
\frac{3}{8}\left(Q_i+3Q_{i+1}+3Q_{i+2}+Q_{i+3}\right)
=30858.9675\ (\mathrm{m^3/s})\mathrm{día}.
\]

\[
\boxed{V_{3/8}=2666.2148\ \mathrm{Mm^3}}.
\]

### 4.4 Newton-Cotes cerrado de grado 4

Para cada bloque de cuatro tramos:

\[
I_{NC4}=\frac{4}{90}
\left(7Q_0+32Q_1+12Q_2+32Q_3+7Q_4\right).
\]

Aplicando tres bloques:

\[
I_{NC4}=30786.6120\ (\mathrm{m^3/s})\mathrm{día},
\]

\[
\boxed{V_{NC4}=2659.9633\ \mathrm{Mm^3}}.
\]

La siguiente tabla reúne las cuatro estimaciones para compararlas en las mismas unidades:

| Método | Integral \((\mathrm{m^3/s})\cdot\mathrm{día}\) | Volumen (Mm³) |
|---|---:|---:|
| Trapecio | 30697.3950 | 2652.2549 |
| Simpson \(1/3\) | 30857.9767 | 2666.1292 |
| Simpson \(3/8\) | 30858.9675 | 2666.2148 |
| Newton-Cotes cerrado \(n=4\) | 30786.6120 | 2659.9633 |

Las cuatro reglas coinciden dentro de \(13.9599\ \mathrm{Mm^3}\), es decir, menos del \(0.53\%\) del valor de Simpson \(1/3\). Esa cercanía es esperable porque todas integran los mismos 13 nodos; la diferencia proviene del orden del error de cada fórmula.

### 4.5 Exceso sobre el caudal base

El volumen base sin temporal es:

\[
V_{\mathrm{base}}=268.15\frac{\mathrm{m^3}}{\mathrm{s}}
\cdot12\cdot86400\frac{\mathrm{s}}{\mathrm{día}}
=278.0179\ \mathrm{Mm^3}.
\]

Usando el resultado de Simpson:

\[
V_{\mathrm{exceso}}=2666.1292-278.0179
=\boxed{2388.1113\ \mathrm{Mm^3}}.
\]

Respecto de la capacidad de Colbún:

\[
\frac{2388.1113}{1544}\cdot100
=\boxed{154.6704\%}.
\]

El exceso calculado equivale aproximadamente a 1.55 veces la capacidad indicada del embalse.

## Pregunta 5: Volumen de lluvia sobre Talca

### 5.1 Volumen total

La lluvia acumulada en cuatro días es \(P(96)=155.8000\ \mathrm{mm}\):

\[
V=155.8\ \mathrm{mm}
\cdot0.001\frac{\mathrm{m}}{\mathrm{mm}}
\cdot232000000\ \mathrm{m^2}
=\boxed{36145600.0000\ \mathrm{m^3}}.
\]

En piscinas olímpicas:

\[
\frac{36145600}{2500}
=\boxed{14458.2400\ \text{piscinas}}.
\]

### 5.2 Lluvia diaria del 23 y 24 de junio

Para el 23 de junio:

\[
P(24)-P(0)=54.6000-0.0000
=\boxed{54.6000\ \mathrm{mm}}.
\]

Con la estimación de la Pregunta 1, para el 24 de junio:

\[
P(48)-P(24)=82.9100-54.6000
=\boxed{28.3100\ \mathrm{mm}}.
\]

Con el valor real:

\[
82.4000-54.6000
=\boxed{27.8000\ \mathrm{mm}}.
\]

La diferencia para el 24 de junio es \(0.5100\ \mathrm{mm}\); el valor del 23 de junio no cambia.

| Concepto | Valor | Unidad |
|---|---:|---|
| Lluvia acumulada en 4 días, \(P(96)\) | 155.8000 | mm |
| Volumen total sobre Talca | 36145600.0000 | m³ |
| Equivalente en piscinas olímpicas | 14458.2400 | piscinas |
| Lluvia del 23 de junio | 54.6000 | mm |
| Lluvia del 24 de junio, con \(P(48)\) estimado | 28.3100 | mm |
| Lluvia del 24 de junio, con \(P(48)\) real | 27.8000 | mm |

El volumen total es del orden de \(36.1\) millones de metros cúbicos, equivalente a más de catorce mil piscinas olímpicas; la diferencia de \(0.51\ \mathrm{mm}\) en \(P(48)\) cambia la lluvia del 24 de junio en esa misma cantidad.

### 5.3 Relación con la integral de la intensidad

Como \(i(t)=P'(t)\), por el Teorema Fundamental del Cálculo:

\[
\int_0^{96}i(t)\,dt=P(96)-P(0).
\]

La integral de la intensidad representa la lluvia acumulada total. La Pregunta 3 aproxima la intensidad mediante diferencias centrales; al integrar esa intensidad se recupera aproximadamente el cambio acumulado de \(P\). De forma análoga, en la Pregunta 4 se integra el caudal para obtener un volumen, porque el caudal es volumen por unidad de tiempo.

### 5.4 Método de integración más confiable

El resultado más confiable es el de Simpson \(1/3\), \(2666.1292\ \mathrm{Mm^3}\), porque tiene error de orden \(h^4\) y usa bloques simétricos. Simpson \(3/8\) entrega un valor prácticamente igual, mientras que trapecio tiene orden \(h^2\). Sin embargo, la precisión real está limitada porque la tabla contiene caudales medios diarios y no mediciones instantáneas.

## Trabajo en equipo

| Integrante | Aporte principal |
|---|---|
| Marcos Hoces | Implementación de los cinco scripts, transcripción de los datos y primera versión del informe. |
| Rosario Torres | Revisión de la pauta, corrección del README y de `requirements.txt`, tablas de volúmenes, apartado de prompts y verificación de que los scripts reproducen `results/`. |

## Prompts utilizados

Se usó OpenCode (modelo Big Pickle) como apoyo para revisar la estructura, la redacción y la reproducibilidad del repositorio. Los cálculos fueron ejecutados con los cinco scripts y contrastados con los valores del informe; la IA no reemplazó la implementación de los métodos.

| N° | Pregunta e inciso | Herramienta y modelo | Prompt (textual) | Qué usó de la respuesta | Cómo lo verificó |
|---:|---|---|---|---|---|
| 1 | Revisión general y entrega | OpenCode, Big Pickle | «Revisa si el repositorio cumple con la pauta del Laboratorio 4 y corrige lo que falte.» | Detección del nombre de repositorio incorrecto, de la falta de tabla de volúmenes y de la falta del apartado de prompts | Se contrastó cada punto con la pauta y se ejecutaron los cinco scripts. |
| 2 | P1.1–P1.4 | OpenCode, Big Pickle | «Verifica la tabla de diferencias divididas y el cálculo de P(48), el error estimado y el error real con los nodos 39, 42, 45, 51, 54 y 57.» | Confirmación de la tabla, de la forma regresiva y del término de error de orden 5 | `python src/p1_newton.py`: P(48) = 82.9100 mm, error estimado = 0.5000 mm y error real = −0.5100 mm. |
| 3 | P2.1–P2.4 | OpenCode, Big Pickle | «Comprueba el sistema de Vandermonde, que Vandermonde y Lagrange coinciden en t = 2.5 y revisa las raíces de P3′(t).» | Verificación de los coeficientes cúbicos, de 5758.8619 m³/s y de la raíz física t* = 2.4419 días | `python src/p2_vandermonde_lagrange.py`; se evaluó P3′ en la raíz y se comprobó que es aproximadamente cero. |
| 4 | P3.1–P3.4 | OpenCode, Big Pickle | «Comprueba las derivadas de lluvia y caudal, el efecto de h y la conversión a m³/h.» | Confirmación de las dos tablas, del cambio de signo de Q′ y de 1 044 000 m³/h | `python src/p3_derivacion.py`; los valores coincidieron con el informe. |
| 5 | P4.1–P4.5 | OpenCode, Big Pickle | «Revisa las cuatro reglas de integración, la conversión de días a segundos y el porcentaje de Colbún.» | Confirmación de los factores \(h\) y de los cuatro volúmenes | `python src/p4_integracion.py`; los cuatro volúmenes y el porcentaje 154.6704 % se reprodujeron sin diferencias. |
| 6 | P5.1–P5.4 | OpenCode, Big Pickle | «Verifica los volúmenes de lluvia, las piscinas, la lluvia diaria del 23 y 24 de junio y el argumento del método más confiable.» | Confirmación de 36 145 600 m³, 14 458.24 piscinas, de la diferencia de 0.5100 mm y del orden del error de cada regla | `python src/p5_volumenes.py`; los valores coincidieron con los del informe. |

**Límite detectado.** El asistente no pudo ejecutar Python en su entorno inicial, de modo que no podía comprobar por sí mismo la reproducibilidad de los resultados. Por eso el equipo ejecutó los cinco scripts y verificó que los diez archivos de `results/` conservaran exactamente el mismo contenido (mismos hashes SHA-256). También se contrastaron el nombre del repositorio y la estructura contra la pauta antes de publicar.
