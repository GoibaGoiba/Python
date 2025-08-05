palavra={"Mundo": "World",
    "Maçã":"Apple",
    "Café":"Coffe",
    "Cadeira":"Chair",
    "Estrela Platinada":"Star Platinum"
    }
plv=input("Digite uma palavra que tenha no dicionário para eu lhe mostrar a tradução em inglês: ")
if plv in palavra:
    print("A palavra {} em inglês fica {}".format(plv,palavra[plv]))
    exit()
else:
    print("A palavra não está no dicionário")