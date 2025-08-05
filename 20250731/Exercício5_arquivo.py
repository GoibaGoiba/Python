import os
from datetime import datetime
name={}
Presença="20250731\\Presença.txt"
data=datetime.now()
agoradata=data.strftime("%d/%m/%y %H:%M/%S")
def Registro():
    data=datetime.now()
    agoradata=data.strftime("%d/%m/%y %H:%M")
    with open(Presença, "a") as Pre:
        while True:
            os.system("cls")
            nome=input("Digite o nome do aluno (Digite sair para encerrar o processo): ")
            os.system("cls")
            if nome == "Sair" or nome == "SAIR" or nome == "sair":
                break
            name[nome]=agoradata
    with open(Presença, "a")as Pre:
        for nome, agoradata in name.items():
            Pre.write("{} -- {}\n".format(nome,agoradata))
    return Registro
def Lista():
    os.system("cls")
    with open(Presença, "r") as Lis:
        nomes=Lis.readlines()
        cont=1
    for i in nomes:
        print("{}\n".format(i))
        cont+=1
    print("Total de presentes: {}\n".format(cont-1))
    return Lista
while True:
    print("====== Sistema De Presença ======\n[1] Registrar Pessoa\n[2] Ver lista de preseneça\n[0] Sair\n=================================")
    res=input(" ")
    if res=="1":
        os.system("cls")
        Registro()
    elif res=="2":
        os.system("cls")
        Lista()
    elif res=="0":
        break