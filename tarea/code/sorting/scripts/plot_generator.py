import os
import re
import matplotlib.pyplot as plt

# Para obtener la ruta de la carpeta sin usar rutas absolutas que se rompen
# use la solucion de este post de stackoverflow:
# https://stackoverflow.com/questions/918154/relative-paths-in-python
directorio_actual = os.path.dirname(os.path.abspath(__file__))
ruta_mediciones = os.path.join(directorio_actual, '../data/measurements')
ruta_graficos = os.path.join(directorio_actual, '../data/plots')

# Diccionarios para guardar los datos de los txt
tiempos_quick = {}
tiempos_merge = {}
tiempos_sort = {}

for archivo in os.listdir(ruta_mediciones):
    if ".txt" not in archivo: 
        continue

    # sacar el tamano del arreglo del inicio del nombre
    match_tamano = re.match(r'^(\d+)', archivo)
    if match_tamano == None: 
        continue
    n = int(match_tamano.group(1))

    ruta_archivo = os.path.join(ruta_mediciones, archivo)
    with open(ruta_archivo, 'r', encoding='utf-8') as f:
        texto = f.read()
        
        # Regex sacado de stackoverflow para atrapar numeros con notacion cientifica (ej: 6.66e+06)
        # https://stackoverflow.com/questions/4703390/how-to-extract-a-floating-number-from-a-string
        regex_numeros = r'(\d+(?:\.\d+)?(?:[eE][+-]?\d+)?)' 
        
        q_m = re.search(r'^QuickSort.*?' + regex_numeros, texto, re.IGNORECASE | re.MULTILINE)
        m_m = re.search(r'^MergeSort.*?' + regex_numeros, texto, re.IGNORECASE | re.MULTILINE)
        s_m = re.search(r'^Sort.*?' + regex_numeros, texto, re.IGNORECASE | re.MULTILINE)

        if q_m:
            if n not in tiempos_quick:
                tiempos_quick[n] = []
            tiempos_quick[n].append(float(q_m.group(1)))
            
        if m_m:
            if n not in tiempos_merge:
                tiempos_merge[n] = []
            tiempos_merge[n].append(float(m_m.group(1)))
            
        if s_m:
            if n not in tiempos_sort:
                tiempos_sort[n] = []
            tiempos_sort[n].append(float(s_m.group(1)))

# Promediar los tiempos para cada tamanio, 
x_quick = sorted(tiempos_quick.keys())
y_quick = []
for x in x_quick:
    promedio = sum(tiempos_quick[x]) / len(tiempos_quick[x])
    y_quick.append(promedio)

x_merge = sorted(tiempos_merge.keys())
y_merge = []
for x in x_merge:
    promedio = sum(tiempos_merge[x]) / len(tiempos_merge[x])
    y_merge.append(promedio)

x_sort = sorted(tiempos_sort.keys())
y_sort = []
for x in x_sort:
    promedio = sum(tiempos_sort[x]) / len(tiempos_sort[x])
    y_sort.append(promedio)

# GRAFICO
# https://www.geeksforgeeks.org/graph-plotting-in-python-set-1/
plt.figure(figsize=(10, 6)) 

plt.plot(x_quick, y_quick, marker='o', label="QuickSort")
plt.plot(x_merge, y_merge, marker='s', label="MergeSort")
plt.plot(x_sort, y_sort, marker='^', label="std::sort")

plt.xlabel('Cantidad de elementos (n)')
plt.ylabel('Tiempo promedio (ms)')
plt.title('Rendimiento Promedio de Algoritmos de Ordenamiento')

# Escala logaritmica para que el gráfico sea entendible a simple vista
plt.xscale('log')
plt.yscale('log')

plt.legend()
plt.grid(True)

# Guardar el archivo en la carpeta de plots
if not os.path.exists(ruta_graficos):
    os.makedirs(ruta_graficos)

guardado = os.path.join(ruta_graficos, 'sorting_time_plot_promedio.png')
plt.savefig(guardado)
print("El grafico se guardo bien en:", guardado)








# graficar memoria, es similar al código para graficar el tiempo
memoria_quick = {}
memoria_merge = {}
memoria_sort = {}

for archivo in os.listdir(ruta_mediciones):
    if ".txt" not in archivo: 
        continue

    match_tamano = re.match(r'^(\d+)', archivo)
    if match_tamano == None: 
        continue
    n = int(match_tamano.group(1))

    ruta_archivo = os.path.join(ruta_mediciones, archivo)
    with open(ruta_archivo, 'r', encoding='utf-8') as f:
        texto = f.read()
        
        regex_numeros = r'(\d+(?:\.\d+)?(?:[eE][+-]?\d+)?)' 
        
        # Regex modificado para buscar el salto de línea y la palabra "Memoria usada:"
        q_m = re.search(r'^QuickSort.*?\n\s*Memoria usada:\s*' + regex_numeros, texto, re.IGNORECASE | re.MULTILINE)
        m_m = re.search(r'^MergeSort.*?\n\s*Memoria usada:\s*' + regex_numeros, texto, re.IGNORECASE | re.MULTILINE)
        s_m = re.search(r'^Sort.*?\n\s*Memoria usada:\s*' + regex_numeros, texto, re.IGNORECASE | re.MULTILINE)

        if q_m:
            if n not in memoria_quick:
                memoria_quick[n] = []
            memoria_quick[n].append(float(q_m.group(1)))
            
        if m_m:
            if n not in memoria_merge:
                memoria_merge[n] = []
            memoria_merge[n].append(float(m_m.group(1)))
            
        if s_m:
            if n not in memoria_sort:
                memoria_sort[n] = []
            memoria_sort[n].append(float(s_m.group(1)))

# Promediar la memoria para cada tamanio
x_quick_m = sorted(memoria_quick.keys())
y_quick_m = []
for x in x_quick_m:
    promedio = sum(memoria_quick[x]) / len(memoria_quick[x])
    y_quick_m.append(promedio)

x_merge_m = sorted(memoria_merge.keys())
y_merge_m = []
for x in x_merge_m:
    promedio = sum(memoria_merge[x]) / len(memoria_merge[x])
    y_merge_m.append(promedio)

x_sort_m = sorted(memoria_sort.keys())
y_sort_m = []
for x in x_sort_m:
    promedio = sum(memoria_sort[x]) / len(memoria_sort[x])
    y_sort_m.append(promedio)


# GRAFICO DE MEMORIA
# Limpiamos la figura por si se dibujó el grafico de tiempo justo antes
plt.clf() 
plt.figure(figsize=(10, 6)) 

plt.plot(x_quick_m, y_quick_m, marker='o', label="QuickSort")
plt.plot(x_merge_m, y_merge_m, marker='s', label="MergeSort")
plt.plot(x_sort_m, y_sort_m, marker='^', label="std::sort")

plt.xlabel('Cantidad de elementos (n)')
plt.ylabel('Memoria promedio usada')
plt.title('Rendimiento Promedio de Algoritmos de Ordenamiento (Memoria)')

# Solo dejamos logaritmo en X. En Y está comentado porque el log(0) da error matemático
plt.xscale('log')
# plt.yscale('log')

plt.legend()
plt.grid(True)

if not os.path.exists(ruta_graficos):
    os.makedirs(ruta_graficos)

guardado_memoria = os.path.join(ruta_graficos, 'sorting_memory_plot_promedio.png')
plt.savefig(guardado_memoria)
print("El grafico de memoria se guardo bien en:", guardado_memoria)









