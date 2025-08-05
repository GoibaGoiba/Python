mult=0
for i in range(1,11):
    print("-"*13)
    print("Tabuada do {}".format(i))
    print("-"*13)
    for j in range(1,11):
        mult=i*j
        print("{} X {} = {}".format(j,i,mult))
    print("-"*13)