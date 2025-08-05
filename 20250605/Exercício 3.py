nome=str(input("Escreva seu nome: "))
senha=str(input("Escreva sua senha agora: "))
while senha == nome:
    print("Senha muito fraca, tente novamente com uma senha diferente.")
    nome=str(input("Escreva seu nome novamente: "))
    senha=str(input("Digite sua senha novamente: "))
else:
    print("Continue")
