somaM=0
somaF=0
for i in range(1,6):
    Fem=int(input("Dentre as 5 pessoas do grupo quantas são mulheres: "))
    Masc=int(input("Dentre as 5 pessoas do grupo quantas são homens: "))
    for j in range(Fem):
        idadeF=int(input("Digite a idade das mulheres: "))
        somaF=idadeF+somaF
    for n in range(Masc):
        idadeM=int(input("Digite a idade dos homens: "))
        somaM=idadeM+somaM
    somaT=Masc+Fem
    idadeT=somaF+somaM
    if somaM==0:
        MediaM=somaM
    else:
        MediaM=somaM/Masc
    if somaF==0:
        MediaF=somaF
    else:
        MediaF=somaF/Fem
    if somaT>0:
        MediaT=idadeT/somaT
    else:
        MediaT=idadeT/somaT
    print("A média de idade das mulheres é {}, a dos homens é {} e a total do grupo é {}".format(MediaF,MediaM,MediaT))
    break