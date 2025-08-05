nomes = []
arquivoNomes="20250729\\nomes.txt"
for i in range(3):
    name=str(input("Digite um nome: "))
    nomes.append(name)
for name in nomes:
    with open(arquivoNomes,"a" ) as EldenRing:
        EldenRing.write(f"{name}\n")