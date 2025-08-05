vog=("A","E","I","O","U","a","e","i","o","u")
cons=("Q","W","R","T","Y","P","S","D","F","G","H","J","K","L","Z","X","C","V","B","N","M","Ç","q","w","r","t","y","p","s","d","f","g","h","j","k","l","z","x","c","v","b","n","m","ç")
letra=str(input("Digite uma letra e eu direi se é vogal ou consoante: "))
if letra in vog:
    print("É uma vogal.")
elif letra in cons:
    print("É uma consoante.")
else:
    print("Não é uma letra")