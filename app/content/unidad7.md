# Unidad 7: Análisis de Relaciones y Relaciones Bivariadas

## 1. Definiciones Clave (Textuales)

> **Nota:** Definiciones extraídas textualmente para garantizar precisión.

### Análisis de Datos Categóricos (Chi-Cuadrado)
* **Variable Categórica:** "es una característica para la cual la escala de medida consiste de un conjunto de categorías."
* **Prueba de Bondad de Ajuste:** "El objetivo es verificar si las frecuencias observadas en cada categoría de la variable se ajustan a las frecuencias esperadas bajo una cierta distribución de probabilidad teórica."
* **Prueba de Independencia:** "El objetivo es verificar si existe dependencia estocástica entre las dos variables clasificatorias." (Hipótesis Nula: Independencia).
* **Prueba de Homogeneidad:** "El objetivo es comprobar si distintas poblaciones son homogéneas respecto a alguna variable de interés."
* **Corrección de Yates:** "Cuando, y siempre que se utilice la distribución $\chi^{2}$, más del 20% de las fe < 5, se debe utilizar la corrección de Yates [...] consiste en restarle 0,5 al valor absoluto de la diferencia entre la frecuencia observada y la frecuencia esperada".

### Regresión y Correlación Lineal
* **Regresión Lineal:** "Estudia la relación funcional que existe entre dos variables. Identifica el modelo o función lineal que une a las variables, estima sus parámetros y, eventualmente, prueba hipótesis acerca de ellos."
* **Correlación Lineal:** "Estudia el grado y sentido de la asociación lineal que hay entre variables y, a diferencia del análisis de regresión, no se identifica ni se estima explícitamente un modelo funcional [...] sólo enfatiza la forma en que se comporta una variable en relación a la otra".
* **Coeficiente de Determinación ($R^2$):** "Mide la proporción de la variación total de la variable dependiente Y, que es explicada por la variación de la variable independiente X."
* **Coeficiente de Correlación de Pearson ($r$):** "Es un estimador muestral del coeficiente de correlación poblacional ($\rho$)." Mide la fuerza y dirección de la relación lineal.

---

## 2. Diferencias y Criterios (Tablas)

### Regresión vs. Correlación
| Concepto | Regresión Lineal | Correlación Lineal |
| :--- | :--- | :--- |
| **Objetivo** | Predecir Y en función de X. Identificar el modelo funcional ($Y = \beta_0 + \beta_1X + \epsilon$). | Medir la **fuerza y dirección** de la asociación lineal. |
| **Variables** | Distingue entre Dependiente (Y) e Independiente (X). | No distingue variables (es simétrica: correlación de X con Y es igual a Y con X). |
| **Parámetros** | Pendiente ($\beta_1$) y Ordenada al origen ($\beta_0$). | Coeficiente $\rho$ (rho). |

### Interpretación de Coeficientes
| Coeficiente | Interpretación | Rango |
| :--- | :--- | :--- |
| **Pendiente ($b_1$)** | Cambio promedio en Y por cada unidad que aumenta X. Si es positiva, relación directa; negativa, inversa. | $-\infty$ a $+\infty$ |
| **Correlación ($r$)** | **$r=1$:** Relación lineal positiva perfecta.<br>**$r=-1$:** Relación lineal negativa perfecta.<br>**$r=0$:** Ausencia de relación lineal. | $-1$ a $+1$ |
| **Determinación ($R^2$)** | Porcentaje de variabilidad explicada. Ej: $R^2=0.80$ significa que el modelo explica el 80% de los cambios en Y. | $0$ a $1$ |

---

## 3. Dudas Frecuentes (Conceptos de Examen)

* **¿Colinealidad?** "Cuando las variables explicativas están fuertemente relacionadas se dice que hay colinealidad. En presencia de colinealidad pueden aparecer como no significativas variables que sí están realmente relacionadas".
* **Relación entre Significancia de X1, X2 y el Modelo:** Puede ocurrir que el modelo global sea significativo, pero una variable individual aparezca como no significativa si está correlacionada con otra variable predictora (redundancia).
* **Correlación Cero:** "Un coeficiente de correlación cero (o próximo a cero) NO implica necesariamente independencia, solo implica ausencia de relación **lineal** (podría haber una relación curvilínea)".

---

## 4. Autoevaluación Unidad 7

Aquí están los ejercicios prácticos extraídos de la autoevaluación (archivo *Autoevaluaciones 5-7.pdf*) y la guía práctica.

### Caso: Centro Comercial (Distancia vs. Clientes)
Datos: Distancia (X) y Nº Clientes (Y).
* **P:** ¿Cuál es el valor de la pendiente ($b_1$)?
    * ✅ **R:** -28,41 (Indica que por cada km de distancia, disminuyen aprox. 28 clientes).
* **P:** ¿En qué porcentaje el modelo propuesto explica el comportamiento de ambas variables? ($R^2 \times 100$)
    * ✅ **R:** 90,28% (Coeficiente de determinación).
* **P:** ¿Considera que la pendiente es significativa al 5%?
    * ✅ **R:** Sí. "Por ser el p-valor < $\alpha$, la pendiente es significativa".

### Preguntas Conceptuales
* **P:** ¿Un coeficiente de correlación cero (o próximo a cero) implica que las variables X e Y son independientes?
    * ✅ **R:** No necesariamente. "Puede ser cero y que las variables estén relacionadas de forma no lineal (ej. cuadrática)".

* **P:** Prueba de Bondad de Ajuste (Caso: Cerdos Landrace 9:3:4).
    * Se compara lo observado (42, 12, 26) con lo esperado teóricamente.
    * **Resultado:** Si el $p-valor > \alpha$, **no se rechaza** la Hipótesis Nula. Los datos "son consistentes con el modelo teórico propuesto".

* **P:** ¿Cuándo usar la Corrección de Yates?
    * ✅ **R:** Cuando es una tabla de $2 \times 2$ (o bondad de ajuste con $gl=1$) y alguna frecuencia esperada es pequeña. Sin embargo, la cátedra especifica: "siempre que se utilice la distribución Chi-cuadrado y más del 20% de las frecuencias esperadas sean < 5".