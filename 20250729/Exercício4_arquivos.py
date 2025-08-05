name={}
Notas="20250729\\Notas.txt"
with open(Notas,"a") as Nt:
    while True:
        nome=str(input("Digite o nome do aluno: "))
        if nome == "sair" or nome == "SAIR" or nome == "Sair":
            break
        nota=int(input("Digite a nota final do aluno: "))
        name[nome]=nota
with open(Notas, "a") as Nt:
    for nome, nota in name.items():
        Nt.write("{} = {}\n".format(nome,nota))