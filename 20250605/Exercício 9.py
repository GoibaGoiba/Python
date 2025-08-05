Norm=0 #Temperatura normal
Fbri=0 #Temperatura febril
Fbre=0 #Temperatura de febre
FbrAl=0 #Temperatura de febre alta
somaTn=0 #Soma temp normal
somaTfil=0 #Soma temp febril
somaTfbr=0 #Soma temp febre
somaTfbrAl=0 #Soma temp febre alta
somaTTP=0 #Soma total da temp
Mediatemp=0 #Media total de temp
MediaNorm=0 #Media da temp normal
MediaFbri=0 #Media febril
MediaFbre=0 #Media febre
MediaFbrAl=0 #Media febre alta
while True:
    Pes=int(input("Digite o número de pessoas à receber a medição de temperatura: "))
    for numP in range(Pes):
        temp=float(input("Digite a temperatura da pessoa: "))
        if temp <= 37.2:
            print("A temperatura está normal.")
            Norm=Norm+1
            somaTn=somaTn+temp
        elif temp >= 37.3 and temp <= 38:
            print("A pessoa está em estado febril:")
            Fbri=Fbri+1
            somaTfil=somaTfil+temp
        elif temp >= 38.1 and temp <= 39:
            print("A pessoa está com febre.")
            Fbre=Fbre+1
            somaTfbr=somaTfbr+temp
        elif temp > 39:
            print("A pessoa está com febre alta.")
            FbrAl=FbrAl+1
            somaTfbrAl=somaTfbrAl+temp
    break                  
if Norm == 0:
    MediaNorm==Norm
else:
    MediaNorm=somaTn/Norm
if Fbri==0:
    MediaFbri==Fbri
else:
    MediaFbri=somaTfil/Fbri
if Fbre==0:
    MediaFbre=Fbre
else:
    MediaFbre=somaTfbr/Fbre
if FbrAl==0:
    MediaFbrAl==FbrAl
else:
    MediaFbrAl=somaTfbrAl/FbrAl
qntTTP=Norm+FbrAl+Fbre+Fbri
somaTTP=somaTfil+somaTfbrAl+somaTn+somaTfbr
Mediatemp=somaTTP/qntTTP
print("A temperatura media geral foi {:.2f}".format(Mediatemp))
print("Foram analisadas {:.0f} na categoria de temperatura normal, a media de temperatura nessa categoria foi {:.2f}".format(Norm,MediaNorm))
print("Foram analisadas {:.0f} na categoria de temperatura febril, a media de temperatura nessa categoria foi {:.2f}".format(Fbri,MediaFbri))
print("Foram analisadas {:.0f} na categoria de temperatura de febre, a media de temperatura nessa categoria foi {:.2f}".format(Fbre,MediaFbre))
print("Foram analisadas {:.0f} na categoria de temperatura de febre alta, a media de temperatura nessa categoria foi {:.2f}".format(FbrAl,MediaFbrAl))