

import numpy as np
from scipy import stats

# Datos
datos = [8.18, 8.17, 8.16, 8.15, 8.17,
         8.21, 8.22, 8.16, 8.19, 8.18]

n = len(datos)
mu0 = 8.20
sigma = 0.02

# Media muestral
xbar = np.mean(datos)
print(f"Media muestral: {xbar:.4f}")

# Estadístico z
z = (xbar - mu0) / (sigma / np.sqrt(n))
print(f"Estadístico z: {z:.4f}")

# Valor p (dos colas)
p_valor = 2 * (1 - stats.norm.cdf(abs(z)))
print(f"Valor p: {p_valor:.6f}")

# Niveles de significancia
alpha_10 = 0.10
alpha_05 = 0.05

print("\n--- Resultados ---")
if p_valor < alpha_10:
    print(f"(a) Con α = 0.10 → Se rechaza H₀. Hay evidencia de que el pH promedio es diferente de 8.20.")
else:
    print(f"(a) Con α = 0.10 → No se rechaza H₀. No hay suficiente evidencia para afirmar que el pH promedio difiere de 8.20.")

if p_valor < alpha_05:
    print(f"(b) Con α = 0.05 → Se rechaza H₀. El pH promedio es significativamente distinto de 8.20.")
else:
    print(f"(b) Con α = 0.05 → No se rechaza H₀. No se detecta diferencia significativa.")