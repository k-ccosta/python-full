numero = int(input("Digite um número: "))

if numero % 2 == 0:
    print(f"{numero} é par")
else:
    print(f"{numero} é ímpar")

# # ---

numero = 0

while True:
    if numero%2==0:
        if numero%11==0 and numero != 0:
            break
        print(numero)
    numero += 1

# Versão Caio

i = 1

while True:
    if i%2==0:
        print(i)
        if i%11==0:
            break
    i += 1