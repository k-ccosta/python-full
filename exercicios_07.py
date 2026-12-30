numero = int(input("Digite um número: "))

eh_primo = True

for i in range(2, numero):
    if numero%1 == 0:
        eh_primo = False

if eh_primo:
    print('primo')
else:
    print('não primo')