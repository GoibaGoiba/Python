fras=str(input("Digite uma frase e lhe direi quantas vogais ela possui: "))
vog=("A","E","I","O","U","a","e","i","o","u")
vogex=0
for letra in fras:
    if letra in vog:
        vogex=vogex+1
print("Na sua frase tem {} vogais".format(vogex))
