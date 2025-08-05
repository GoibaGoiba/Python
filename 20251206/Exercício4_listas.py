lista=[]
sorteados=[]
import random
while True:
    nomes=str(input("Digite nomes para uma lista (0 para sair): "))
    if nomes=="0":
        break
    lista.append(nomes)
for j in range(len(lista)):
    print("A lista de alunos a serem sorteados é {}".format(lista))
    x=random.choice(lista)
    sorteados.append(x)
    print("O aluno sorteado foi {}".format(x))
    lista.remove(x)
    print("A lista dos sorteados é {}".format(sorteados))