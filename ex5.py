contatos = {
    "Mariana": "47 99999-1111",
    "Lucas": "47 98888-2222"
}

contatos["Fernanda"] = "47 97777-3333"
del contatos["Lucas"]
contatos["Mariana"] = "47 99999-0000"

nome_busca = "Fernanda"
if nome_busca in contatos:
    print(f"{nome_busca} está na agenda. Telefone: {contatos[nome_busca]}")
else:
    print(f"{nome_busca} não foi encontrado(a).")