# Programa para contar palabras en un archivo de texto
from collections import Counter



# 1. Pedir al usuario la ruta de un archivo de texto
ruta = input("Ingrese la ruta del archivo de texto: ")

# 2. Leer el contenido del archivo.
try:
    with open(ruta, 'r') as archivo:
        contenido = archivo.read()
        print(f"El contenido del archivo es: {contenido}")
except FileNotFoundError:
    print(f"El archivo {ruta} no existe")
    exit()
except Exception as e:
    print(f"Error al leer el archivo: {e}")
    exit()

# 3. Separar en palabras.
palabras = contenido.split()

# 4. Contar número total de palabras.
total_palabras = len(palabras)


# 5. (Opcional) Mostrar las 10 palabras más frecuentes y su conteo.
print(f"El total de palabras es: {total_palabras}")

# 5. (Opcional) Mostrar las 10 palabras más frecuentes y su conteo.
palabras_frecuentes = Counter(palabras).most_common(10)
print(f"Las 10 palabras más frecuentes son: {palabras_frecuentes}")

