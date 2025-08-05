supermercado={
    "café":15.00,
    "achocolatado":10.00,
    "pão":4.00,
    "arroz":10.00
}
print("**"*30)
for chave,valor in supermercado.items():
    print("O {} custa R$ {}".format(chave,valor))

print("**"*30)
while True:
    produto=input("Informe o produto a ser pesquisado (escreva 'fim' para sair): ")
    if produto =='fim':
        break
    if produto in supermercado:
        print("O produto {} custa R$ {}".format(produto,supermercado[produto]))
    else:
        print("O produto {} não foi encontrado".format(produto))