altura=float(input("Qual a altura do reservatório em cm: "))
largura=float(input("Qual a largura do reservatório em cm: "))
compr=float(input("Qual o comprimentodo reservatório em cm: "))
cons=float(input("Qual o seu consumo médio diário (Litros/dia): "))
cap=altura*largura*compr
lit=cap/1000
aut=lit/cons
print("A capacidade total do reservatório em litro é {:.2f}".format(lit))
print("A autonomia do reservatório em dia é {:.2f}".format(aut))
if aut<2:
    print("A classificação de consumo de autonomia é de um consumo elevado")
elif aut>=2 and aut<=7:
    print("A classificação de consumo de autonomia é de um consumo moderado")
elif aut>7:
    print("A classificação de consumo de autonomia é de um consumo reduzido")
