#Criando Arquivo
nome_do_arquivo="20250729\\exemplo4.txt"

#Escrevendo no Arquivo
with open(nome_do_arquivo, "w") as EldenRing:
    EldenRing.write("primeira\n")
    EldenRing.write("Segunda\n")
    EldenRing.write("Terceira\n")

#Abrindo o Arquivo
with open(nome_do_arquivo, "r") as EldenRing:
    #Linha Toda
    linha=EldenRing.readline()
    print(f"1: {linha}")
    #Somente 5 Caracteres
    linha=EldenRing.readline(5)
    print(f"2: {linha}")
    #Somente 10 Caracteres ou Fim da Linha
    linha=EldenRing.readline(10)
    print(f"3: {linha}")
    #Somente 10 Caracteres ou Fim da Linha  
    linha=EldenRing.readline(10)
    print(f"4: {linha}")