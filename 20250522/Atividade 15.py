nome=str(input("Qual seu nome: "))
idade=int(input("Qual sua idade: "))
if idade>=18:
    cnh=str(input("Possui CNH? (S/N): "))
    if cnh=="S":
        veiculo=str(input("Possui carro? (S/N): "))
        if veiculo=="N":
            print("Precisa comprar um carro")
        elif veiculo=="S":
            print("Aproveite-o e dirija")
    elif cnh=="N":
        print("Precisa tira a habilitação")
        veiculo=str(input("Possui carro? (S/N): "))
        if veiculo=="S":
            print("Vai precisar da CNH para dirigir ele")
        elif veiculo=="N":
            print("Vai precisar tirar a CNH e comprar um carro para pode dirigir")
else:
    print("Muito jovem para dirigir")
    veiculo=str(input("Possui carro? (S/N): "))
    if veiculo=="N":
        print("Compre depois de tirar a CNH")
    if veiculo=="S":
        print("Tire a CNH para poder dirigir")