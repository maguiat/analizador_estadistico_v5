# Unidad 5: Distribuciones Continuas de Probabilidad (Normal y T de Student)

## 1. Definiciones Clave (Textuales)

> **Nota:** Definiciones extraídas textualmente para precisión conceptual.

### Distribución Normal
* **Definición:** "Es un modelo teórico que permite describir variables aleatorias continuas. Su representación gráfica tiene forma de campana y es simétrica respecto a su media."
* **Características:**
    * "Es asintótica al eje de las abscisas (se acerca indefinidamente sin tocarlo)."
    * "El área bajo la curva es igual a 1 (lo que representa el 100% de la probabilidad)."
    * "Es simétrica respecto a la media ($\mu$): el 50% de los datos está a la izquierda y el 50% a la derecha."
* **Parámetros:** Queda definida por dos parámetros: la **Media ($\mu$)** (ubicación central) y la **Desviación Estándar ($\sigma$)** (dispersión).

### Distribución Normal Estándar ($z$)
* **Definición:** "Es un caso particular de la distribución normal donde la media es igual a 0 ($\mu=0$) y la desviación estándar es igual a 1 ($\sigma=1$)."
* **Puntaje Z (Estandarización):** "Indica a cuántas desviaciones estándar se encuentra un valor ($x$) respecto de su media ($\mu$)."

### Distribución T de Student
* **Definición:** "Se utiliza para inferencias cuando se desconoce la desviación estándar poblacional ($\sigma$) y/o el tamaño de la muestra es pequeño ($n < 30$)."
* **Características:**
    * "Es simétrica y con forma de campana, similar a la Normal, pero **platicúrtica** (más aplanada en el centro y con colas más pesadas)."
    * "Depende de un único parámetro: los **grados de libertad ($gl$)**."
* **Convergencia:** "A medida que aumentan los grados de libertad (o el tamaño de muestra), la distribución t se aproxima a la Distribución Normal Estándar."

---

## 2. Fórmulas y Tablas Comparativas

### Fórmulas de Estandarización

| Distribución | Fórmula | Cuándo usarla |
| :--- | :--- | :--- |
| **Normal ($z$)** | $$z = \frac{x - \mu}{\sigma}$$ | Cuando conocemos $\sigma$ poblacional o $n \ge 30$. |
| **T de Student ($t$)** | $$t = \frac{\overline{x} - \mu}{\frac{s}{\sqrt{n}}}$$ | Cuando $\sigma$ es desconocida y usamos el desvío muestral ($s$). |

> **Nota sobre Grados de Libertad ($gl$):** Para la T de Student, se calculan como $$gl = n - 1$$

### Diferencias Clave: Normal vs. T de Student

| Característica | Distribución Normal | Distribución T de Student |
| :--- | :--- | :--- |
| **Desvío Estándar** | Conocido ($\sigma$) | Desconocido (se estima con $s$) |
| **Tamaño de Muestra** | Generalmente grandes ($n \ge 30$) | Pequeñas ($n < 30$) |
| **Forma** | Mesocúrtica (Campana estándar) | Platicúrtica (Colas más altas, centro bajo) |
| **Parámetros** | $\mu$ y $\sigma$ | Grados de libertad ($n-1$) |

---

## 3. Autoevaluación Unidad 5

Estas preguntas han sido extraídas del archivo de autoevaluaciones correspondientes a esta unidad.

* **P:** Para una variable aleatoria continua, la probabilidad de asumir un valor exacto (ej. $P(x=5)$) es:
    * ✅ **R:** 0 (Cero).

* **P:** ¿Cuál es el área total bajo la curva de una distribución de probabilidad continua?
    * ✅ **R:** 1.

* **P:** En la Distribución Normal Estándar, ¿cuáles son los valores de sus parámetros?
    * ✅ **R:** Media = 0 y Desviación Estándar = 1.

* **P:** ¿Qué sucede con la distribución t de Student a medida que aumentan los grados de libertad?
    * ✅ **R:** Se asemeja cada vez más a la Distribución Normal Estándar.

* **P:** Si calculamos la probabilidad de que $z$ sea mayor a un valor positivo (ej. $P(z > 1.96)$) y obtenemos el resultado de la tabla, ¿qué debemos hacer si la tabla nos da la probabilidad acumulada izquierda (menor que)?
    * ✅ **R:** Restar el valor de tabla a 1 ($1 - P_{tabla}$).

* **P:** ¿Cuál de las siguientes es una característica de la Distribución Normal?
    * ✅ **R:** Es simétrica respecto a su media.