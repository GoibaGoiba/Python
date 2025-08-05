num=[]
par=[]
impar=[]
while True:
    lista=int(input("Informe números para uma lista (0 para sair): "))
    if lista==0:
        break
    num.append(lista)
num.sort()
print("A lista é {}".format(num))
for i in num:
    if i %2==0:
        par.append(i)
    else:
        impar.append(i)
impar.sort()
par.sort()
print("A lista dos pares é {}".format(par))
print("A lista dos números impares é {}".format(impar))
soma=sum(num)
print("A soma da lista completa é {}".format(soma))