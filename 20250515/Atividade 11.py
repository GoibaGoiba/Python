peso=float(input("Indique seu peso: "))
altura=float(input("Indique sua altura: "))
imc=(peso/altura**2)
print("Seu IMC é {:.2f}".format(imc))