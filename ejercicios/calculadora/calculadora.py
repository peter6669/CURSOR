def calculadora():
    # Pide al usuario una operación (suma, resta, multiplicación, división) y dos números.
    numero1 = float(input("Ingrese el primer número: "))
    numero2 = float(input("Ingrese el segundo número: "))

    # 2. Pedir al usuario la operación a realizar.
    operacion = input("Ingrese la operación a realizar: ")

    # 3. Realizar la operación.
    if operacion == "+":
        resultado = numero1 + numero2
    elif operacion == "-":
        resultado = numero1 - numero2
    elif operacion == "*":
        resultado = numero1 * numero2

    print(f"El resultado de la operación es: {resultado}")

# Recorrer números del 1 al 50. Si el número es múltiplo de 3, imprimir "Fizz"; de 5, imprimir "Buzz"; de ambos, "FizzBuzz"; si no, el número.
def fizzbuzz():
    for i in range(1, 51):
        if i % 3 == 0 and i % 5 == 0:
            print("FizzBuzz")
        elif i % 3 == 0:
            print("Fizz")
        elif i % 5 == 0:
            print("Buzz")
        else:
            print(i)

#fizzbuzz()

# GENERAL UN DICCIONARIO DE DATOS CON DOS COLUMNAS, QUE TENGAN 50 REGISTROS. LA PRIMERA COLUMNA DEBE SER UN NUMERO DE 1 A 50 Y LA SEGUNDA DEBE SER EL CUADRADO DE ESSE NUMERO.
def diccionario_de_datos_2():
    diccionario = []
    for i in range(1, 51):
        dato1 = i
        dato2 = i ** 2
        linea = f"{dato1} {dato2}"
        diccionario.append(linea)
    return diccionario

# calcular la media de cada una de las filas del diccionario de datos.
def calcular_media_de_filas(datos):
    datos = datos.split(" ")
    media = (int(datos[0]) + int(datos[1])) / 2
    return media

import matplotlib.pyplot as plt
import streamlit as st

import matplotlib.pyplot as plt
import streamlit as st

datos_grafico = []

# Nota: Si diccionario_de_datos_2() devuelve un dict y los números están en los valores,
# cambia la siguiente línea por: for i in diccionario_de_datos_2().values():
for i in diccionario_de_datos_2():
    media = calcular_media_de_filas(i)
    datos = i.split(" ")
    linea = {
        "datos1": int(datos[0]),
        "datos2": int(datos[1]),
        "media": media
    }
    datos_grafico.append(linea)

# Extraemos las listas de valores para los ejes X e Y fuera del bucle
eje_x = [fila["datos1"] for fila in datos_grafico]
eje_y = [fila["media"] for fila in datos_grafico]

# Creamos la figura y graficamos una sola vez con todos los datos
fig, ax = plt.subplots()
ax.bar(eje_x, eje_y)
ax.set_xlabel("Datos 1")
ax.set_ylabel("Media")
ax.set_title("Gráfico de Barras")

# Mostramos el gráfico en Streamlit
st.pyplot(fig)


