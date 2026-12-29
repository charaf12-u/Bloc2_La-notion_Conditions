# ==> sign dun number

n1 = int(input("entrer premier number"))
n2 = int(input("entrer dexiem number"))

print("******************************")
if n1 == 0 or n2 == 0 :
    print("Produit nul")
elif (n1 < 0 and n2 < 0 ) or ((n1 > 0 and n2 > 0 )) :
    print("Produit positif")
else :
    print("Produit négative ")