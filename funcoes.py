
def somar(n1, n2):
    return n1 + n2

def subtrair(n1, n2):
    return n1 - n2

def multiplicar(n1, n2):
    return n1 * n2

def dividir(n1, n2):
    return n1 / n2


def porcentagem(n1, n2):
    return (n1 * n2) / 100


n1 = int(input("Digite o Primeiro Número: "))
n2 = int(input("Digite o Segundo Número: "))


print("Soma:", somar(n1, n2))
print("Subtração:", subtrair(n1, n2))
print("Multiplicação:", multiplicar(n1, n2))
print("Divisão:", dividir(n1, n2))


print("A porcentagem é: " , porcentagem(n1, n2))
