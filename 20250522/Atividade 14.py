nome=input("Qual seu nome?: ")
nota=float(input("Qual sua nota?: "))
if nota>8:
    print("Uma nota excelente, meus parabéns!")
elif nota>7:
    print("Muito bom")
elif nota==7:
    print("Satisfatorio")
elif nota<=6:
    print("Desenpenho ruim")
elif nota<=3:
    print("Péssimo")
elif nota==0:
    print("Cara, só desiste de tudo seu inútil.")