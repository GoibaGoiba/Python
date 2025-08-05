menor=999999
maior=0
soma=0
for n in range(1,8):
    num=int(input("Digite um número inteiro: "))
    soma=soma+num
    media=soma/n
    if num > maior:
        maior = num
    if num < menor:
        menor = num
print("O menor é {}, o maior é {} e a média é {}".format(menor,maior,media))