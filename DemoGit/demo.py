def sumar(a, b):
    return a + b


def restar(a, b):
    return a - b


def multiplicar(a, b):
    return a * b


def dividir(a, b):
    if b == 0:
        return "No se puede dividir entre 0"
    return a / b


def potencia(a, b):
    return a ** b


def main():
    a = 10
    b = 2
    print(f"Suma: {sumar(a, b)}")
    print(f"Resta: {restar(a, b)}")
    print(f"Multiplicación: {multiplicar(a, b)}")
    print(f"División: {dividir(a, b)}")
    print(f"Potencia: {potencia(a, b)}")


if __name__ == "__main__":
    main()
