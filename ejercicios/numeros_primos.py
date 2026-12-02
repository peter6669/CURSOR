# crear una funcion que determine si un numero es primo
def es_primo(n):
    if n <= 1:
        return False
    for i in range(2, n):
        if n % i == 0:
            return False
    return True
print(es_primo(7))

# crear una funcion que determine los numeros primos hasta un numero n
def primos(n):
    return [i for i in range(2, n+1) if es_primo(i)]
print(primos(10))

