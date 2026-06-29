N = int(10)
som  = 0
nbr_admis = 0
nbr_ajourne = 0
for i in range(N):
    prenom = str(input("Entrez votre prénom : "))
    note = int(input("Entrez votre la note : "))

    # controle de la note
    while note < 0 or note > 20:
        print("Note invalide. Veuillez entrer une note entre 0 et 20.")
        note = int(input("Ressaisissez la note : "))
    
        
    som += note
    
    # voir s'il est admis ou non
    if note >= 10:
        print("Etudiant : ", prenom)
        print("Note : ", note)
        print("Resultat : admis")
        nbr_admis += 1
    else:
        print("Etudiant : ", prenom)
        print("Note : ", note)
        print("Resultat : echooueeeee")
        nbr_ajourne += 1

moyenne = som / N


print("La moyenne de la classe est : ", moyenne)
print("Le nombre d'admis' : ", nbr_admis)
print("Le nombre d'ajournes : ", nbr_ajourne)
if moyenne >= 12:
    print("Appreciattion : la classe a bien travailé")
else:  
    print("Appreciattion : la classe n'a pas bien travailé")
