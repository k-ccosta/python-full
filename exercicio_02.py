input_numero_1 = int(input("Digite um número: "))
input_numero_2 = int(input("Digite outro número: "))
input_numero_3 = int(input("Digite outro número: "))

# if input_numero_1 != input_numero_2 and input_numero_2 != input_numero_3 and input_numero_1 != input_numero_3:
#     maior_numero = input_numero_1

#     if input_numero_2 > maior_numero:
#         maior_numero = input_numero_2

#     if input_numero_3 > maior_numero:
#         maior_numero = input_numero_3

#     print(maior_numero)
# else:
#     print("Há valores repetidos")

if input_numero_1 > input_numero_2 and input_numero_1 > input_numero_3:
    print(f'{input_numero_1} é o maior número')
elif input_numero_2 > input_numero_1 and input_numero_2 > input_numero_3:
    print(f'{input_numero_2} é o maior número')
else:
    print(f'{input_numero_3} é o maior número')