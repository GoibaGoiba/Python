result=0
correta=0
errado=0
while True:
    mult=int(input("Digite o número que você deseja treinar a tabuada: "))
    for i in range(1,11,1):
        res=int(input("{} X {} = ".format(mult,i)))
        result=mult*i
        if res==result:
            print("Resposta correta!")
            correta=correta+1
        else:
            print("Incorreto, o valor correto era {}".format(result))
            errado=errado+1
    print("Você acertou {}, e errou {}".format(correta,errado))
    break