import math
def soma(n1,n2):
    soma=n1+n2
    return soma
def subtração(n1,n2):
    sub=n1-n2
    return sub
def multiplicação(n1,n2):
    multi=n1*n2
    return multi
def divisão(n1,n2):
    div=n1/n2
    return div
def resto(n1,n2):
    rest=n1%n2
    return rest
def divisãoINT(n1,n2):
    divINT=n1//n2
    return divINT
def raiz(n1,n2):
    rz1=math.sqrt(n1+n2)
    return rz1
def exponencial(n1,n2):
    expo=n1**n2
    return expo
print('Bem vindo a calculadora')
num1=int(input("Digite o primeiro número: "))
num2=int(input("Digite o segundo número: ")) 
num3=int(input("Digite 1 para somar: \n2 para subtrair: \n3 para multiplicação: \n4 para dividir: \n5 para obter o resto da divisão: \n6 valor inteiro da divisão: \n7 raiz quadrada: \n8 exponencial: \n"))
if num3==1:
    print("O valor da soma é {} + {} = {}".format(num1,num2,soma(num1,num2)))
elif num3==2:
    print("O valor da subtração é {} - {} = {}".format(num1,num2,subtração(num1,num2)))
elif num3==3:
    print("O valor da multiplicação é {} * {} = {}".format(num1,num2,multiplicação(num1,num2)))
elif num3==4:
    print("O valor da divisão é {} / {} = {}".format(num1,num2,divisão(num1,num2)))
elif num3==5:
    print("O valor da divisão é {} / {} = {} e o valor da resto da divisão é {}".format(num1,num2,divisão(num1,num2),resto(num1,num2)))
elif num3==6:
    print("O valor da divisão inteira é {} // {} = {}".format(num1,num2,divisãoINT(num1,num2)))
elif num3==7:
    print("O valor da raiz quadrada da soma dos dois números é {}".format(raiz(num1,num2)))
elif num3==8:
    print("O valor da exponenciação é {}".format(exponencial(num1,num2)))
else:
    print("Comando invalido")