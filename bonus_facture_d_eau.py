
volume = int(input("Entrer le volume en m3 : "))

s = 0

print("**********************")

if volume < 0:
    print("Volume not valid!")

elif volume <= 6:
    s = volume * 2
    print(f"À payer : {s:.2f} DH")

elif volume <= 20:
    s = 6 * 2 + (volume - 6) * 5
    print(f"À payer : {s:.2f} DH")

else:
    volume -= 20
    s = 6 * 2 + 14 * 5 + volume * 8
    print(f"À payer : {s:.2f} DH")
