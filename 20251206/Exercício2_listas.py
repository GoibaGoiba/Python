lista=[]
while True:
    i=str(input("Escreva palavras à serem adicionadas a uma lisa (0 para sair): "))
    if i=="0":
        break
    lista.append(i)
plv=str(input("Digite a palavra escrita que deseja contar: "))
if plv in lista:
    x=lista.count(plv)
    print("A palavra foi contada {} vez/vezes".format(x))
else:
    print("Essa palavra não está na lista.")