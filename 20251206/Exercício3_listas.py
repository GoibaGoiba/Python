nums=[]  #Lista de números base
numrp=[]  #Lista de números com repetição
numsrp=[]  #Lista de números sem repetição
while True:
    i=int(input("Digite números para serem adicionados a uma lista (0 para sair): "))
    if i==0:
        break
    nums.append(i)
nums.sort()
print("A lista de todos os números {}".format(nums))
for j in nums:
    if nums.count(j) >1:
        numrp.append(j)
    else:
        numsrp.append(j)
numrp.sort()
print("A lista dos números repetidos é {}".format(numrp))
numsrp.sort()
print("A lista dos números sem repetição é {}".format(numsrp))