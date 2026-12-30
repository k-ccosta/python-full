lista = []

numero = int(input("Digite um número: "))

lista.append(numero)

print(f"Lista = {lista}")

notas = []

while True:
    nota = float(input("Digite uma nota ou -1 para sair: "))

    if nota == -1:
        break

    notas.append(nota)

print(notas)