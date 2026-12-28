# if True:
#     print("teste1")
#     print("teste2")

# print("estou fora\n")

if False:
    print("teste1")
    print("teste2")

print("estou fora\n")

# ---

usuario_logado = True
assinatura_ativa = False

if usuario_logado and assinatura_ativa:
    print("Pode assistir ao filme\n")
else:
    print("Não pode assistir ao filme\n")

# ---

email = "email@email.com"
senha = '1234'

email_digitado = input("Digite seu e-mail: ")
senha_digitada = input("Digite sua e-mail: ")

if email == email_digitado and senha == senha_digitada:
    print("Seja bem-vindo(a)")
else:
    print("E-mail ou senha incorretos")