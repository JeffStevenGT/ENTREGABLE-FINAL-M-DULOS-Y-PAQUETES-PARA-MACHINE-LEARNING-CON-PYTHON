import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# ------------------------------------------------------------------------

# CREACION DE DATOS
print("\n--- CREACION DE DATOS ---")

datos_musica = {
    'Producto': ['Guitarra', 'Bateria', 'Teclado', 'Microfono', 'Bajo'],
    'Precio': [850, 1200, 600, 150, 900],
    'Cantidad': [5, 2, 8, 15, 4],
    'Ciudad': ['Trujillo', 'Arequipa', 'Lima', 'Cusco', 'Piura']
}

df = pd.DataFrame(datos_musica)  # DataFrame
print(df)

# ------------------------------------------------------------------------

# MANIPULACION DE DATOS
print("\n--- MANIPULACION DE DATOS ---")

# Nueva columna "ventas"
print("\nNueva columna: Ventas")

df['Ventas'] = df['Precio'] * df['Cantidad']
print(df)

# Estadisticas
print("\nEstadisticas:")

print(f"Promedio: {df['Ventas'].mean()}")
print(f"Venta Maxima: {df['Ventas'].max()}")
print(f"Venta Minima: {df['Ventas'].min()}")
print(f"Suma Total: {df['Ventas'].sum()}")

# ------------------------------------------------------------------------

# FILTRADO DE DATOS
print("\n--- FILTRADO DE DATOS ---")

print("\nVentas en Lima:")
print(df[df['Ciudad'] == 'Lima'])

print("\nVentas mayores a 1000:")
print(df[df['Ventas'] > 1000])

print("\nCantidad vendida mayor a 5:")
print(df[df['Cantidad'] > 5])

# ------------------------------------------------------------------------

# CALCULOS CON NUMPY
print("\n--- CALCULOS CON NUMPY ---")

# Extraemos la columna y la convertimos
ventas_array = df['Ventas'].to_numpy()

# Usamos 'np.' para llamar a las formulas matematicas de NumPy
print(f"Media: {np.mean(ventas_array)}")
print(f"Desviacion Estandar: {np.std(ventas_array):.2f}")
print(f"Maximo: {np.max(ventas_array)}")
print(f"Minimo: {np.min(ventas_array)}")

# ------------------------------------------------------------------------

# VISUALIZACION DE DATOS CON MATTPLOTLIB
print("\n--- VISUALIZACION DE DATOS CON MATTPLOTLIB ---")

# Preparamos un lienso grande de 15x5
plt.figure(figsize=(15, 5))

# 1. Barras (posicion 1 de 3)
plt.subplot(1, 3, 1)
plt.bar(df['Producto'], df['Ventas'], color='blue')
plt.title('Ventas por Producto')

# 2. Linea (posicion 2 de 3)
plt.subplot(1, 3, 2)
plt.plot(df['Producto'], df['Cantidad'], marker='o', color='red')
plt.title('Cantidad por Producto')

# 3. Pastel (posicion 3 de 3)
plt.subplot(1, 3, 3)
ventas_ciudad = df.groupby('Ciudad')['Ventas'].sum()  # primero agrupamos
plt.pie(ventas_ciudad, labels=ventas_ciudad.index, autopct='%1.1f%%')
plt.title('Ventas por Ciudad')

# Mostramos los graficos en pantalla
plt.show()

# ------------------------------------------------------------------------

# ANALISIS DE RESULTADOS
print("\n--- ANALISIS DE RESULTADOS ---")

# Buscamos el Indice del max y min para saber q producto es
prod_estrella = df.loc[df['Ventas'].idxmax(), 'Producto']
prod_flojo = df.loc[df['Ventas'].idxmin(), 'Producto']
ciudad_top = df.groupby('Ciudad')['Ventas'].sum().idxmax()

print(f"1. Mayor venta: {prod_estrella}")
print(f"2. Ciudad con mayor volumen: {ciudad_top}")
print(f"3. Promedio de ventas: {df['Ventas'].mean()}")
print("4. Variacion: si existe variacion, evidenciada por la desviacion estandar calculada antes.")
print(f"5. Promocionar mas: {prod_flojo} (es el que genera menos ingresos).")

# ------------------------------------------------------------------------

# NUEVO DATASET MASIVO
print("\n--- NUEVO DATASET MASIVO ---")

# Usamos listas simples para la base
prods = ['Guitarra', 'Bajo', 'Bateria', 'Teclado', 'Microfono',
         'Violin', 'Flauta', 'Saxofon', 'Trompeta', 'Piano']
ciudades = ['Lima', 'Arequipa', 'Trujillo', 'Cusco', 'Piura']

# Usamos numpy.random para que invente 30 filas y no tener que tipear a mano
datos_grandes = {
    'Producto': np.random.choice(prods, 30),
    'Precio': np.random.randint(50, 1500, 30),
    'Cantidad': np.random.randint(1, 20, 30),
    'Ciudad': np.random.choice(ciudades, 30),
    'Region': [f'Region_{i}' for i in range(1, 31)]
}

df_grande = pd.DataFrame(datos_grandes)
df_grande['Ventas'] = df_grande['Precio'] * df_grande['Cantidad']

# Graficos finales
plt.figure(figsize=(10, 5))

# Histograma de ventas
plt.subplot(1, 2, 1)
plt.hist(df_grande['Ventas'], color='purple')
plt.title('Histograma de Ventas')

# Dispersion (Precio vs Cantidad)
plt.subplot(1, 2, 2)
plt.scatter(df_grande['Precio'], df_grande['Cantidad'], color='orange')
plt.title('Dispersion: Precio vs Cantidad')

plt.show()
