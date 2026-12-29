n = int(input("Digite um número: "))

a = 1
b = 1

for i in range(n):
    print(a)
    proximo_numero = a + b
    a = b
    b = proximo_numero

# ---

# n = int(input("Digite um número: "))

# lista_fibonacci = []
# a = 0
# b = 1

# for i in range(n):
#     proximo_numero = a + b
#     a = b
#     b = proximo_numero
#     lista_fibonacci.append(proximo_numero)

# print(lista_fibonacci)