alunos={}
for i in range(3):
    chave=input("Digite o nome do aluno: ")
    valor=input("Digite a nota do aluno: ")
    alunos[chave]=valor
for chave,valor in alunos.items():
    print("O aluno {} tirou a nota {}".format(chave,valor))
soma=sum(alunos.values())
media=soma/3
print("A média da turma foi {:.2f}".format(media))