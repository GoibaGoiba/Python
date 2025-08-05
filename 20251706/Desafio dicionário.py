contatos={}
while True:
    nome=input("Digite o nome do contato: ")
    telefone=int(input("Digite o telefone do contato: "))
    Email=input("Digite o e-mail do contato: ")
    contatos[nome]=[telefone,Email]
    parar=input("se desejar sair digite (sair): ")
    if parar=="sair":
        break
for nome,(telefone,Email) in contatos.items():
    print("Nome: {} | Telefone: {} | E-mail: {}".format(nome,telefone,Email))