# Unidad 4: Medidas de Tendencia Central y de Dispersión

## 1. Medidas de Tendencia Central (MTC)

> **Definición General:** "Son valores típicos alrededor de los cuales se agrupan los datos de la población o muestra, y que representan dicho conjunto."

* **Media Aritmética ($\overline{X}$):** "Medida que resulta de sumar todos los valores obtenidos, divididos por el número total de observaciones."
    * *Nota:* "Es la MTC más representativa", pero "Se ve afectada por la presencia de valores extremos".
* **Mediana ($\tilde{X}$):** "valor de la distribución que ocupa la posición: $(\tilde{X})_{0} = \frac{n}{2} + 0,5$."
    * *Nota:* "No se ve afectada por la presencia de valores extremos (robusta)." Deja a su izquierda y derecha el 50% de la distribución.
* **Moda ($\hat{X}$):** "es el valor (o valores) de la distribución que se presenta(n) con mayor frecuencia."

### Medidas de Posición
* **Percentil (i-ésimo):** "es el valor de la distribución que ocupa la posición: $(P_{i})_{0} = \frac{(i \times n)}{100} + 0,5$."

---

## 2. Medidas de Dispersión (MD)

> **Definición General:** "indican la variabilidad (concentración o dispersión) de los datos en torno a una MTC, y se calculan sólo para variables cuantitativas".

* **Rango o Recorrido (R):** "Considera los 'extremos' de la distribución sin tener en cuenta qué ocurre al interior de la misma." ($R = x_{Max} - x_{Min}$).
* **Rango Intercuartílico ($R_I$):** "Se la interpreta como el número de unidades que contienen el 50% central de la distribución." ($R_I = P_{75} - P_{25}$).
* **Varianza ($S^2$):** "Es la suma de los cuadrados de las desviaciones respecto de la media [...], dividido por el número de observaciones menos 1".
* **Desviación Estándar (S o DE):** "Es la raíz cuadrada de la Varianza. Mantiene las mismas unidades que los datos de la distribución."
* **MAD (Desviación Absoluta respecto a la Mediana):** "es la mediana del valor absoluto de las distancia entre cada valor de la distribución y su mediana."
    * *Uso:* "Frente a la presencia de valores extremos (outliers), es conveniente utilizar la mediana en lugar de la media aritmética; y una buena medida de dispersión para acompañarla es la MAD."
* **Coeficiente de Variación (CV):** "Es una medida de dispersión relativa y surge del cociente entre la DE y la media, multiplicado por 100."

---

## 3. Criterios de Interpretación (Tablas Clave)

### Representatividad de la Media (Coeficiente de Variación)
| Valor del CV | Interpretación Textual |
| :--- | :--- |
| **≤ 20%** | "la media es representativa." |
| **> 20%** | La media NO es representativa (los datos son muy dispersos). |

### Asimetría de Fisher ($A_s$)
Comportamiento de los datos alrededor de la media (Sesgo, relacionado con el 3er momento).

| Valor de $A_s$ | Tipo de Asimetría | Interpretación Textual |
| :--- | :--- | :--- |
| **> 0,3** | **Positiva (+)** | "presenta mayor concentración de valores a la izquierda de la media" (cola a la derecha). |
| **Entre -0,3 y 0,3** | **Simétrica** | "la distribución es perfectamente simétrica [...] o levemente asimétrica". |
| **< -0,3** | **Negativa (-)** | "presenta mayor concentración de valores a la derecha de la media" (cola a la izquierda). |

### Curtosis ($C_U$)
Grado de agrupamiento o apuntamiento (relacionado con el 4to momento).

| Valor de $C_U$ | Tipo de Curtosis | Interpretación Textual |
| :--- | :--- | :--- |
| **> 0,3** | **Leptocúrtica** | "más homogénea respecto a la media" (muy apuntada). |
| **Entre -0,3 y 0,3** | **Mesocúrtica** | "se distribuye uniformemente respecto a la media" (Similar a la Normal). |
| **< -0,3** | **Platicúrtica** | "más heterogénea respecto a la media" (aplanada). |

---

## 4. Dudas Frecuentes (Conceptos de Examen)

* **¿Media o Mediana?** "si hay datos muy grandes o muy pequeños [la media] puede no ser la medida de tendencia central más adecuada ya que es muy sensible a valores extremos". En ese caso, la mediana puede ser más útil.
* **¿Qué medida acompaña a cuál?**
    * Media ($\overline{X}$) va con Desviación Estándar (S).
    * Mediana ($\tilde{X}$) va con MAD.
* **¿Qué significa Media ± Error Estándar?** Estima "cuán parecida será su media a la de otros investigadores". El intervalo tiene una probabilidad del **68%** de contener a la verdadera media poblacional.
* **¿Qué significa Media ± 2 Errores Estándar?** Intervalo con probabilidad del **95%** de contener a la media poblacional.
* **¿Qué significa Media ± 3 Errores Estándar?** Intervalo con probabilidad superior al **99%**.

---

## 5. Autoevaluación Unidad 4

### Preguntas Conceptuales
* **P:** ¿Qué indican las medidas de Dispersión?
    * ✅ **R:** La variabilidad de los datos en torno a una medida de Tendencia Central.

* **P:** ¿Qué información nos brinda el Coeficiente de Variación en una determinada distribución?
    * ✅ **R:** El grado de representatividad de la Media Aritmética.
    * ✅ **R:** El comportamiento de las Medidas de Dispersión. 