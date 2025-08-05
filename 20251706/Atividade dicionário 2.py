fruta={}
for i in range(3):
    chave=input("Digite o nome da fruta que deseja cadastrar: ")
    valor=input("Digite o preço da fruta: ")
    fruta[chave]=valor
for chave,valor in fruta.items():
    print("A fruta {} custa R$ {}".format(chave,valor))