numero = int(input("Digite um número: "))

eh_primo = numero > 1

for i in range(2, numero):
    if numero%i == 0:
        eh_primo = False

if eh_primo:
    print('primo')
else:
    print('não primo')