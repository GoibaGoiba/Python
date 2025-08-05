#Nome do Arquivo
nome_do_arquivo="20250729\\exemplo.txt"

with open(nome_do_arquivo, "w") as EldenRing:
#Escrevendo no Arquivo
    EldenRing.write("Hello, SESI!\n")
    EldenRing.write("Segunda linha de texto.\n")

with open(nome_do_arquivo, "a") as EldenRing:
    EldenRing.write("Linha adicionada ao final do arquivo\n")

#Abrindo o Arquivo como Somente Leitura
with open(nome_do_arquivo,"r") as EldenRing:
    "Lendo o Conteúdo do Arquivo"
    Conteúdo=EldenRing.read()

#Imprimindo o Arquivo
print(Conteúdo)