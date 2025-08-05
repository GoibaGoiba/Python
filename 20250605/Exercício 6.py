inv=str(input("Digite uma frase: "))
res=str(input("Quer ver uma coisa legal?: [S/N]")).upper()
invertido=inv[::-1]
if res == "S":
    print("Inverti sua frase AHAHAHA", invertido)