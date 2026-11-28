Análisis del movimiento de un carrito mediante Python

1. Descripción del proyecto

Este proyecto realiza el análisis matemático y computacional del movimiento de un carrito a partir de datos experimentales almacenados en un archivo CSV.

Mediante Python se procesa la información de tiempo y posición para construir un modelo de regresión polinomial de segundo grado. A partir de este modelo se calculan la velocidad, la aceleración y el coeficiente de determinación (R²).

2. Objetivos

* Procesar datos experimentales de posición y tiempo.
* Aplicar regresión polinomial de segundo grado.
* Evaluar el ajuste mediante el coeficiente R².
* Obtener las funciones de velocidad y aceleración mediante derivadas.
* Representar gráficamente el comportamiento del movimiento.
* Interpretar los resultados desde el punto de vista físico.

3. Tecnologías utilizadas

* Python 3
* NumPy: cálculos numéricos y ajuste polinomial.
* Pandas: lectura y procesamiento de datos CSV.
* Matplotlib: generación de gráficas.

4. Estructura del repositorio

* archivo4.py: código principal del análisis.
* carrito4 (1).csv: datos experimentales de tiempo y posición.
* README.md: documentación del proyecto.
* requirements.txt: dependencias necesarias.

5. Requisitos e instalación

Se requiere Python 3 instalado.

Instalar las bibliotecas mediante:

pip install -r requirements.txt

6. Cómo ejecutar el programa

1. Descargar o clonar el repositorio.
2. Mantener el archivo Python y el CSV en la misma carpeta.
3. Instalar las dependencias.
4. Ejecutar el siguiente comando:

python archivo4.py

El programa procesa los datos y genera tres gráficas: posición contra tiempo, velocidad contra tiempo y aceleración contra tiempo.

7. Modelo matemático

Se utiliza un polinomio de segundo grado:

x(t) = At² + Bt + C

A partir de este modelo se obtienen:

* Velocidad: v(t) = 2At + B
* Aceleración: a(t) = 2A

El coeficiente R² permite evaluar la calidad del ajuste polinomial.

8. Bitácora de uso de inteligencia artificial

La inteligencia artificial se utilizó como herramienta de apoyo durante el desarrollo y revisión del proyecto.

Decisión 1. Procesamiento de datos

Se utilizó IA como apoyo para organizar la lectura del archivo CSV y el ordenamiento de los datos por tiempo. Se mantuvo la estructura de procesamiento utilizada en el programa.

Decisión 2. Regresión polinomial

Se revisó la implementación del ajuste de segundo grado para representar matemáticamente la posición del carrito.

Decisión 3. Cálculo de derivadas

Se utilizó apoyo de IA para comprender y revisar la obtención de las funciones de velocidad y aceleración a partir del polinomio.

Decisión 4. Representación gráfica

Se revisó la organización de las gráficas para presentar los datos experimentales y los resultados del modelo de manera clara.

Las sugerencias de IA se consideran herramientas de apoyo y deben contrastarse con el funcionamiento del código y los fundamentos matemáticos.

9. Aprendizajes

Este proyecto permitió aplicar conocimientos de programación, análisis de datos, regresión matemática, derivadas y cinemática, relacionando herramientas computacionales con problemas de Ingeniería Mecatrónica.
