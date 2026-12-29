# ==> Course en taxi

prix = float(input ("entrer le prix au compteur :"))
h = int(input ("entrer heur :"))

print("*************************************")
if prix <= 0 :
    print ("prix not valide !!!!!!!!!!!!!!!!!")
else :
    if h <= 0 and h > 23 :
        print ("heur not valid !!!!!!!!!!!!!")
    else :
        print ("prix :" , prix)
        print ("heur :" , h)
        if h < 6 or h >= 20 :
            print("payer : " , prix * 1.5)
        else :
            print ("payer :" , prix)