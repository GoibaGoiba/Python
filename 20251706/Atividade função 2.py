import math
def bhaskara(n1,n2,n3):
    delta=(n2**2)-4*n1*n3
    if delta<0:
        return print("A raiz não existe")
    else:
        x1=-(n2+delta**0.5)/(2*n1)
        x2=+(n2+delta**0.5)/(2*n1)
        return  print("O resultado da conta de Bhaskara é (x1,x2,delta) {}, {}, {}".format(x1,x2,delta))
def area_do_quadrado(n1):
    area=n1**2
    return area
def cubo(n1):
    volume=n1**3
    return volume
def Menu():
    Resposta=int(input("Bem-vindo ao Menu: \n1. Calcular Bhaskara \n2. Calcular a Área do Quadrado \n3. Calcular Volume do Cubo \n4. Sair \nEscolha uma opção: "))
    if Resposta==1:
        num1=int(input("Digite um número para ser o A em Bhaskara: "))
        num2=int(input("Digite um número para ser o B em Bhaskara: "))
        num3=int(input("Digite um número para ser o C em Bhaskara: "))
        if num1==0:
            print("O valor de A deve ser diferente de 0")
        else:
            print("    "*10)
            bhaskara(num1,num2,num3)
            print("    "*10)
    elif Resposta==2:
        num1=int(input("Digite o valor do lado do quadrado: "))
        if num1==0:
            print("O lado do quadrado precisa ser diferente de 0")
        else:
            print("A Área do quadrado é {}".format(area_do_quadrado(num1)))
            print("    "*10)
    elif Resposta==3:
        num1=int(input("Digite o valor do lado do cubo: "))
        if num1==0:
            print("O lado do cubo precisa ser diferente de 0")
        else:
            print("O volume do cubo é {}".format(cubo(num1)))
            print("    "*10)
    elif Resposta==4:
        print("Saindo do programa")
    elif Resposta !=1 and 2 and 3 and 4:
        print("    "*10)
        print("Opção inválida")
        print("Tente novamente")
        print("    "*10)
while True:
    Menu()