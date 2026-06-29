
# compte les nombres positifs
nbr_positif = int(0)

# compte les nombres pairs
nbr_pair = int(0)

# compte les nombres impairs
nbr_impair = int(0)

# fait la somme des nombres positifs
som = int(0)

nbr = int(input("entreer le nombre : ")) # 5

while nbr != 0:

    if nbr < 0:
        print("les nombres negatif sont refusés")
    else:
        som += nbr
        nbr_positif += 1
        
        if nbr % 2 == 0:
            nbr_pair+=1
        else:
            nbr_impair+=1
            
    nbr = int(input("continuer a saisir un nombre : "))
   
if som == 0 or nbr_positif == 0:
    print("Aucune valeur positive n’a été saisie")
else:
    moyenne = som / nbr_positif
    print("Somme : ", som)
    print("Nombre de valeurs positives : ", nbr_positif)
    print("Nombres pairs : ", nbr_pair)
    print("Nombres impairs : ", nbr_impair)
    print("Moyenne : ",moyenne)




# La saisie s’arrête lorsque l’utilisateur tape 0.

# ==== contraire avec tantque ========

# La saisie continue tantque l’utilisateur ne tape pas 0.
