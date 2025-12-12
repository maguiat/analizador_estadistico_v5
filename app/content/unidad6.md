# Unidad 6: Muestreo y Estimación Puntual e Intervalar

## 1. Definiciones Clave (Textuales)

> **Nota:** Estas definiciones son textuales para facilitar la identificación en los exámenes.

### Conceptos Básicos de Muestreo
* **Población:** "La totalidad de elementos sobre los cuales se quiere inferir."
* **Muestra:** "Un subconjunto de la población seleccionado de acuerdo con una regla o plan definido."
* **Muestreo:** "La técnica para la selección de una muestra a partir de una población."
* **Censo:** "Estudio de todos los elementos que componen la población bajo investigación."
* **Unidad de Análisis:** "El objeto o individuo del cual se obtiene la información."

### Estadísticos vs. Parámetros (¡Muy Importante!)
* **Parámetro:** "Es una medida descriptiva de una población (ej: media poblacional $\mu$, varianza poblacional $\sigma^2$)."
* **Estadístico:** "Es una medida descriptiva de una muestra (ej: media muestral $\bar{x}$, desvío muestral $s$). Se considera una variable aleatoria porque su valor depende de la muestra seleccionada."

### Estimación
* **Estimador:** "Es una variable aleatoria cuyas propiedades permiten estimar el valor del parámetro poblacional. Por ejemplo: la media muestral es un estimador de la media poblacional."
* **Estimación Puntual:** "Un único número que se utiliza para estimar un parámetro de la población desconocido."
* **Estimación por Intervalos:** "Rango de valores dentro del cual se espera que se encuentre el parámetro poblacional, con un cierto nivel de confianza."

---

## 2. Tipos de Muestreo



| Tipo | Definición Textual | Métodos Incluidos |
| :--- | :--- | :--- |
| **Probabilístico** | "Todos los elementos de la población tienen una probabilidad conocida y no nula de ser seleccionados." | • **Aleatorio Simple:** Sorteo o azar simple.<br>• **Sistemático:** Selección a intervalos regulares ($k$).<br>• **Estratificado:** División en subgrupos homogéneos (estratos) y selección aleatoria dentro de ellos.<br>• **Por Conglomerados:** Selección de grupos heterogéneos (conglomerados) y censo dentro del grupo elegido. |
| **No Probabilístico** | "La probabilidad de elección de cada unidad no es conocida (depende del investigador)." | • **Accidental/Casual:** Se eligen los disponibles.<br>• **Por Cuotas:** Se fijan cupos por características.<br>• **Intencional/Juicio:** Según criterio del experto. |

---

## 3. Propiedades de los Buenos Estimadores

Para que un estadístico sea un buen estimador, debe cumplir con:

| Propiedad | Descripción Textual |
| :--- | :--- |
| **Insesgamiento** | "Cuando el promedio (esperanza) de los valores del estimador es igual al parámetro poblacional." (No tiene error sistemático). |
| **Eficiencia** | "Entre dos estimadores insesgados, es más eficiente el que tiene **menor varianza** (menor error estándar)." |
| **Consistencia** | "A medida que aumenta el tamaño de la muestra ($n$), el valor del estimador se acerca más al valor del parámetro (converge en probabilidad)." |
| **Suficiencia** | "Si utiliza toda la información contenida en la muestra." |

---

## 4. Teoremas y Errores

### Teorema del Límite Central (TCL)
* **Definición:** "Si se extraen todas las muestras posibles de tamaño $n$ de una población (cualquiera sea su distribución), la distribución de las medias muestrales se aproximará a una **distribución normal** a medida que $n$ sea suficientemente grande ($n \ge 30$)."

### Error Estándar vs. Desviación Estándar
* **Desviación Estándar ($S$):** Mide la dispersión de los datos originales de la muestra.
* **Error Estándar ($\sigma_{\bar{x}}$):** "Mide la variabilidad de los promedios muestrales respecto de la media de la población." (Es la desviación estándar de la distribución de medias).

---

## 5. Autoevaluación Teórica (Unidad 6)

Selección de preguntas teóricas extraídas de la Guía de Trabajos Prácticos y Autoevaluaciones.

* **P:** ¿Cuál es la diferencia principal entre un **estadístico** y un **parámetro**?
    * ✅ **R:** El estadístico es una medida numérica que describe una característica de una **muestra**, mientras que el parámetro describe una característica de una **población**.

* **P:** ¿En qué consiste el muestreo **Estratificado**?
    * ✅ **R:** Se divide a la población en subgrupos homogéneos (estratos) y luego se toma una muestra aleatoria de cada uno de esos estratos para asegurar representatividad.

* **P:** ¿Qué significa un **Nivel de Confianza** del 95% ($1-\alpha = 0,95$)?
    * ✅ **R:** Significa que si tomáramos 100 muestras distintas y calculáramos un intervalo para cada una, esperamos que **95 de esos intervalos contengan el verdadero parámetro poblacional**.

* **P:** ¿Qué es el **Error de Muestreo**?
    * ✅ **R:** Es la diferencia entre el resultado obtenido de una muestra (estadístico) y el resultado que se obtendría si se censara a toda la población (parámetro). Se debe al hecho de observar solo una parte de la población.

* **P:** Si queremos reducir el error de estimación (hacer el intervalo más preciso), ¿qué debemos hacer con el tamaño de la muestra?
    * ✅ **R:** Aumentar el tamaño de la muestra ($n$). (A mayor $n$, menor error estándar).