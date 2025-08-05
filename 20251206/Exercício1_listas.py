num=[]
mult=1
while True:
    lista=int(input("Informe números para uma lista (0 para sair): "))
    if lista==0:
        break
    num.append(lista)
print("A lista é {}".format(num))
soma=sum(num)
print("A soma dos números na lista é {}".format(soma))
num.sort()
print("O menor número da lista é {}".format(num[0]))
num.reverse()
print("O maior número da lisa é {}".format(num[0]))
for numero in num:
    mult*=numero
print("A multiplicação de todos os números dessa lista é {}".format(mult))