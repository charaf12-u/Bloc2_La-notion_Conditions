note = float(input("Veuillez entrer une note entre 0 et 20 : "))
match note :
    case note if note < 0 or note > 20 :
        print("Note invalide !")
    case note if note < 10 :
        print("Non admis")
    case note if note < 12 :
        print("Passable")
    case note if note < 14 :
        print("Assez bien")
    case note if note < 16 :
        print("Bien")
    case note if note <= 20 :
        print("Très bien")
    
    