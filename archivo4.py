import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import os

# ==========================================
# 1. LEER ARCHIVO CSV
# ==========================================

carpeta = os.path.dirname(os.path.abspath(__file__))
ruta = os.path.join(carpeta, "carrito4 (1).csv")

df = pd.read_csv(ruta)

t = df["t"].to_numpy(dtype=float)
x = df["x"].to_numpy(dtype=float)

# Ordenar datos por tiempo
orden = np.argsort(t)
t = t[orden]
x = x[orden]

if len(t) < 3:
    raise ValueError("Se necesitan al menos 3 datos.")

if not np.all(np.isfinite(t)) or not np.all(np.isfinite(x)):
    raise ValueError("Hay datos no validos en el CSV.")

# ==========================================
# 2. AJUSTE POLINOMIAL DE SEGUNDO GRADO
# ==========================================

coeficientes = np.polyfit(t, x, 2)

polinomio = np.poly1d(coeficientes)

A = coeficientes[0]
B = coeficientes[1]
C = coeficientes[2]

x_ajuste = polinomio(t)

# ==========================================
# 3. COEFICIENTE DE DETERMINACION R2
# ==========================================

SSE = np.sum((x - x_ajuste)**2)
SST = np.sum((x - np.mean(x))**2)

if SST != 0:
    R2 = 1 - (SSE / SST)
else:
    R2 = np.nan

# ==========================================
# 4. CALCULAR VELOCIDAD Y ACELERACION
# ==========================================

velocidad = np.polyder(polinomio, 1)
aceleracion = np.polyder(polinomio, 2)

# ==========================================
# 5. MOSTRAR RESULTADOS
# ==========================================

print("\n===================================")
print(" ANALISIS DEL MOVIMIENTO DEL CARRITO")
print("===================================")

print("\n1. AJUSTE POLINOMIAL")

print("Ecuacion de posicion:")
print("x(t) =", polinomio)

print("\nCoeficientes:")
print("A (cuadratico) =", A)
print("B (lineal) =", B)
print("C (independiente) =", C)

print("\n2. COEFICIENTE DE DETERMINACION")

print("R2 =", R2)

print("\n3. ECUACION DE VELOCIDAD")

print("v(t) =", velocidad)

print("\n4. ECUACION DE ACELERACION")

print("a(t) =", aceleracion)

print("\nAceleracion constante =", 2*A, "m/s^2")

# ==========================================
# 6. INTERPRETACION FISICA
# ==========================================

print("\n===================================")
print(" INTERPRETACION DE RESULTADOS")
print("===================================")

if np.isnan(R2):
    print("No se puede determinar R2.")
elif R2 >= 0.95:
    print("El ajuste es excelente.")
elif R2 >= 0.80:
    print("El ajuste es bueno.")
elif R2 >= 0.50:
    print("El ajuste es moderado.")
else:
    print("El ajuste es bajo.")

if A > 0:
    print("La velocidad aumenta con el tiempo.")
    print("La aceleracion es positiva.")
elif A < 0:
    print("La velocidad disminuye con el tiempo.")
    print("La aceleracion es negativa.")
else:
    print("La velocidad permanece constante.")
    print("La aceleracion es cero.")

print("\nVelocidad inicial del modelo =", B, "m/s")
print("Aceleracion del modelo =", 2*A, "m/s^2")

# ==========================================
# 7. VALORES PARA LAS GRAFICAS
# ==========================================

t_curva = np.linspace(min(t), max(t), 300)

x_curva = polinomio(t_curva)
v_curva = velocidad(t_curva)
a_curva = aceleracion(t_curva)

# ==========================================
# GRAFICA 1: POSICION CONTRA TIEMPO
# ==========================================

plt.figure(figsize=(9, 6))

plt.scatter(t, x, color="blue",
            label="Datos experimentales")

plt.plot(t_curva, x_curva, color="red",
         linewidth=2, label="Ajuste polinomial")

plt.xlabel("Tiempo (s)")
plt.ylabel("Posicion (m)")
plt.title("Posicion contra tiempo")

ecuacion = "x(t) = %.4ft^2 + %.4ft + %.4f" % (A, B, C)

plt.text(0.05, 0.95,
         ecuacion + "\nR2 = %.4f" % R2,
         transform=plt.gca().transAxes,
         verticalalignment="top",
         bbox=dict(facecolor="white", alpha=0.8))

plt.legend()
plt.grid(True)
plt.tight_layout()

# ==========================================
# GRAFICA 2: VELOCIDAD CONTRA TIEMPO
# ==========================================

plt.figure(figsize=(9, 6))

plt.plot(t_curva, v_curva, color="green",
         linewidth=2, label="Velocidad")

plt.xlabel("Tiempo (s)")
plt.ylabel("Velocidad (m/s)")
plt.title("Velocidad contra tiempo")

plt.text(0.05, 0.95,
         "v(t) = %.4ft + %.4f" % (2*A, B),
         transform=plt.gca().transAxes,
         verticalalignment="top",
         bbox=dict(facecolor="white", alpha=0.8))

plt.legend()
plt.grid(True)
plt.tight_layout()

# ==========================================
# GRAFICA 3: ACELERACION CONTRA TIEMPO
# ==========================================

plt.figure(figsize=(9, 6))

plt.plot(t_curva, a_curva, color="purple",
         linewidth=2, label="Aceleracion")

plt.xlabel("Tiempo (s)")
plt.ylabel("Aceleracion (m/s^2)")
plt.title("Aceleracion contra tiempo")

plt.text(0.05, 0.95,
         "a(t) = %.4f" % (2*A),
         transform=plt.gca().transAxes,
         verticalalignment="top",
         bbox=dict(facecolor="white", alpha=0.8))

plt.legend()
plt.grid(True)
plt.tight_layout()

# ==========================================
# 8. MOSTRAR GRAFICAS
# ==========================================

plt.show()
