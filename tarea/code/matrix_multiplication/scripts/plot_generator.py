import os
import re
import matplotlib.pyplot as plt

# 1. Configuracion de carpetas a prueba de fallos
# Use la solucion de este post de stackoverflow para las rutas relativas
# https://stackoverflow.com/questions/918154/relative-paths-in-python
script_dir = os.path.dirname(os.path.abspath(__file__))

# Ojo: ahora apuntamos a matrix_multiplication, no sorting
ruta_mediciones = os.path.join(script_dir, '../data/measurements')
ruta_graficos = os.path.join(script_dir, '../data/plots')

# Diccionarios para guardar las listas de tiempos
datos_strassen = {}
datos_naive = {}

# 2. Ciclo para leer todos los archivos y promediar
for archivo in os.listdir(ruta_mediciones):
    if not archivo.endswith("_mea.txt"): 
        continue

    # Sacamos el n (ej: 16) del inicio del nombre "16_densa..."
    match_dim = re.match(r'^(\d+)', archivo)
    if not match_dim: 
        continue
    dimension = int(match_dim.group(1))

    ruta_archivo = os.path.join(ruta_mediciones, archivo)
    with open(ruta_archivo, 'r', encoding='utf-8') as f:
        contenido = f.read()
        
        # Regex copiado de stackoverflow para la notacion cientifica (ej: 4.43e+06)
        # https://stackoverflow.com/questions/4703390/how-to-extract-a-floating-number-from-a-string
        regex_flotante = r'(\d+(?:\.\d+)?(?:[eE][+-]?\d+)?)'
        
        # Ojo: aca cambiamos QuickSort/MergeSort por Strassen/Naive
        s_m = re.search(r'^Strassen.*?' + regex_flotante, contenido, re.IGNORECASE | re.MULTILINE)
        n_m = re.search(r'^Naive.*?' + regex_flotante, contenido, re.IGNORECASE | re.MULTILINE)

        if s_m:
            if dimension not in datos_strassen: datos_strassen[dimension] = []
            datos_strassen[dimension].append(float(s_m.group(1)))
            
        if n_m:
            if dimension not in datos_naive: datos_naive[dimension] = []
            datos_naive[dimension].append(float(n_m.group(1)))

# 3. Preparamos los arreglos finales calculando el promedio
x_strassen = sorted(datos_strassen.keys())
y_strassen = []
for x in x_strassen:
    promedio = sum(datos_strassen[x]) / len(datos_strassen[x])
    y_strassen.append(promedio)

x_naive = sorted(datos_naive.keys())
y_naive = []
for x in x_naive:
    promedio = sum(datos_naive[x]) / len(datos_naive[x])
    y_naive.append(promedio)


# 4. Graficamos style universitario
# Base de GeeksforGeeks ("Two lines on same graph")
# https://www.geeksforgeeks.org/graph-plotting-in-python-set-1/
plt.figure(figsize=(10, 6))

plt.plot(x_strassen, y_strassen, marker='o', label="Strassen")
plt.plot(x_naive, y_naive, marker='s', label="Naive")

# Etiquetas para matrices
plt.xlabel('Dimensión de la matriz (n x n)')
plt.ylabel('Tiempo promedio (ms)')
plt.title('Rendimiento de Multiplicación de Matrices')

# Log escalas de stackoverflow, igual que en sorting porque las dimensiones crecen rapido
# https://stackoverflow.com/questions/773814/plot-logarithmic-axes-with-matplotlib-in-python
plt.xscale('log')
plt.yscale('log')

plt.legend()
plt.grid(True)

# Crear la carpeta plots si no existe y guardar
if not os.path.exists(ruta_graficos):
    os.makedirs(ruta_graficos)

archivo_final = os.path.join(ruta_graficos, 'matrix_time_plot_promedio.png')
plt.savefig(archivo_final)
print("Gráfico de matrices guardado exitosamente en:", archivo_final)








# similar al anterior pero crea el gráfico para la memoria
memoria_strassen = {}
memoria_naive = {}

# 2b. Ciclo para leer todos los archivos y atrapar la memoria
for archivo in os.listdir(ruta_mediciones):
    if not archivo.endswith("_mea.txt"): 
        continue

    match_dim = re.match(r'^(\d+)', archivo)
    if not match_dim: 
        continue
    dimension = int(match_dim.group(1))

    ruta_archivo = os.path.join(ruta_mediciones, archivo)
    with open(ruta_archivo, 'r', encoding='utf-8') as f:
        contenido = f.read()
        
        regex_flotante = r'(\d+(?:\.\d+)?(?:[eE][+-]?\d+)?)'
        
        # Regex que da un salto de línea (\n) para buscar "Memoria usada:"
        s_mem = re.search(r'^Strassen.*?\n\s*Memoria usada:\s*' + regex_flotante, contenido, re.IGNORECASE | re.MULTILINE)
        n_mem = re.search(r'^Naive.*?\n\s*Memoria usada:\s*' + regex_flotante, contenido, re.IGNORECASE | re.MULTILINE)

        if s_mem:
            if dimension not in memoria_strassen: memoria_strassen[dimension] = []
            memoria_strassen[dimension].append(float(s_mem.group(1)))
            
        if n_mem:
            if dimension not in memoria_naive: memoria_naive[dimension] = []
            memoria_naive[dimension].append(float(n_mem.group(1)))

# 3b. Preparamos los arreglos finales calculando el promedio de memoria
x_strassen_m = sorted(memoria_strassen.keys())
y_strassen_m = []
for x in x_strassen_m:
    promedio = sum(memoria_strassen[x]) / len(memoria_strassen[x])
    y_strassen_m.append(promedio)

x_naive_m = sorted(memoria_naive.keys())
y_naive_m = []
for x in x_naive_m:
    promedio = sum(memoria_naive[x]) / len(memoria_naive[x])
    y_naive_m.append(promedio)


# 4b. Graficamos la memoria
# MUY IMPORTANTE: Limpiar el lienzo antes de dibujar para que no se mezcle con el gráfico de tiempo
plt.clf()
plt.figure(figsize=(10, 6))

plt.plot(x_strassen_m, y_strassen_m, marker='o', label="Strassen")
plt.plot(x_naive_m, y_naive_m, marker='s', label="Naive")

# Etiquetas para matrices (Memoria)
plt.xlabel('Dimensión de la matriz (n x n)')
plt.ylabel('Memoria promedio usada')
plt.title('Rendimiento de Multiplicación de Matrices (Memoria)')

# Solo dejamos escala logarítmica en el eje X
plt.xscale('log')
# plt.yscale('log') # Comentado porque el logaritmo de 0 da error y rompe Python

plt.legend()
plt.grid(True)

if not os.path.exists(ruta_graficos):
    os.makedirs(ruta_graficos)

archivo_final_mem = os.path.join(ruta_graficos, 'matrix_memory_plot_promedio.png')
plt.savefig(archivo_final_mem)
print("Gráfico de memoria guardado exitosamente en:", archivo_final_mem)




