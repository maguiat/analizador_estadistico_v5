# Unidad 3: Organización de la Información

## 1. Definiciones Clave (Textuales)

> **Nota:** Definiciones extraídas textualmente para precisión en exámenes.

### Sobre Frecuencias
* **Frecuencia Absoluta Simple ($n_i$):** "Es el número de veces que se repite o observa cada valor de la variable."
* **Frecuencia Relativa Simple ($f_i$):** "Es el cociente entre la frecuencia absoluta simple y el tamaño de la muestra ($n$). Nos habla de la participación de ese valor en el total de la muestra."
    * Fórmula: $$f_i = \frac{n_i}{n}$$
* **Frecuencia Porcentual Simple ($p_i$):** "Es la frecuencia relativa simple multiplicada por 100."
    * Fórmula: $$p_i = f_i \times 100$$
* **Frecuencia Absoluta Acumulada ($N_i$):** "Es la suma acumulada de las frecuencias absolutas simples." (Indica cuántos casos hay *hasta* cierto valor).
* **Intervalos de Clase:** "Son subdivisiones o subconjuntos numéricos de igual tamaño, en los cuales se ha particionado la variable."
* **Marca de Clase ($x'_i$):** "Es el punto medio del intervalo de clase y es el valor que representa a todo el intervalo para el cálculo de algunos estadísticos."

### Sobre Gráficos
* **Diagrama de Tallo y Hoja:** "Es un híbrido entre una tabla y una gráfica. Se utiliza para conjuntos de datos pequeños y permite visualizar la forma de la distribución sin perder la información individual."
* **Gráfico de Barras:** "Se utiliza para representar variables cualitativas (nominales u ordinales) o cuantitativas discretas."
* **Histograma:** "Gráfico de barras (unidas entre sí) que se utiliza para representar variables cuantitativas continuas (o discretas con muchos valores)."
* **Polígono de Frecuencias:** "Se construye uniendo con una línea los puntos medios (marcas de clase) de los techos de los rectángulos del histograma."
* **Ojiva de Galton:** "Gráfico de línea que se utiliza para representar frecuencias acumuladas (absolutas, relativas o porcentuales)."

---

## 2. Clasificación de Gráficos según Variable

Esta tabla es fundamental para responder preguntas sobre qué gráfico elegir:

| Tipo de Variable | Gráficos Recomendados | Características |
| :--- | :--- | :--- |
| **Cualitativa** (Nominal/Ordinal) | • Gráfico de Sectores (Torta)<br>• Gráfico de Barras (Simples o Agrupadas)<br>• Pictograma | Muestran proporciones o conteos por categoría. |
| **Cuantitativa Discreta** | • Gráfico de Barras<br>• Tallo y Hoja | Para valores enteros y contables. |
| **Cuantitativa Continua** | • Histograma<br>• Polígono de Frecuencias<br>• Ojiva (para acumuladas) | Las barras van pegadas (continuidad). Usan intervalos reales. |

### Fórmulas para Intervalos
Para agrupar datos continuos en intervalos:
1.  **Rango ($R$):** $$R = x_{max} - x_{min}$$
2.  **Amplitud ($A$):** $$A = \frac{R}{k}$$ (Donde $k$ es el número de intervalos deseados).

---

## 3. Autoevaluación Unidad 3

### Ejercicios de Gráficos y Conceptos

* **P:** El siguiente gráfico corresponde al número de alumnos según su rendimiento académico... (Gráfico de barras separadas con categorías "Bajo", "Medio", "Alto").
    * **a) ¿Cuál es el tipo de variable?**
        * ✅ **R:** Cualitativa (Ordinal).
    * **b) ¿Cuál es el nivel de medición?**
        * ✅ **R:** Ordinal.

* **P:** ¿Cuál de los siguientes gráficos se utiliza para representar **frecuencias acumuladas**?
    * ✅ **R:** Ojiva de Galton.

* **P:** Si deseamos representar gráficamente la variable "Estado Civil", ¿qué gráfico sería adecuado?
    * ✅ **R:** Gráfico de Sectores (o Barras).

* **P:** ¿Qué representa la **frecuencia relativa**?
    * ✅ **R:** La proporción de valores en cada categoría respecto al total ($n_i/n$).

* **Caso 1: Venta de Televisores (24 meses)**
Datos: 67, 84, 91, 83... (Serie de valores).
* **P:** ¿Cuál es el tipo de variable?
    * ✅ **R:** Cuantitativa Discreta.
* **P:** ¿Nivel de medición?
    * ✅ **R:** Métrico (Razón).

---

## 4. Dudas Frecuentes (Guía Práctica)

* **¿Cuándo usar un Gráfico de Barras y cuándo un Histograma?**
    * **Barras:** Las barras están **separadas**. Se usa para variables cualitativas o cuantitativas discretas.
    * **Histograma:** Las barras están **pegadas** (adyacentes). Se usa para variables cuantitativas continuas (intervalos).

* **¿Qué información muestra la frecuencia acumulada?**
    * Indica la cantidad (o porcentaje) de observaciones que son **menores o iguales** al límite superior de un intervalo o valor dado. No tiene sentido calcularla para variables nominales (porque no tienen orden).