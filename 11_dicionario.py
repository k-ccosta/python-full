usuario = {
    "nome":"Kelvin",
    "email":"kelvin@email.com",
    "telefone":92999998888
}

print(usuario["nome"])
print(usuario.get("nome"))
print(usuario.get("ID", "N/A")) # vantagem de usar o get