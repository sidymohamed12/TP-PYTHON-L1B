nom = str(input("Entrez votre nom : "))
age = int(input("Entrez votre âge : "))
distance = float(input("Entrez votre distance : "))
type = str(input("Entrez votre type (simple ou aller-retour) : "))

while type != "simple" and type != "aller-retour":
    print("Type de trajet invalide. Veuillez entrer 'simple' ou 'aller-retour'.")
    type = str(input("Entrez votre type (simple ou aller-retour) : "))

prix_base = distance * 100
reduction = 0

if type.lower().strip() == "Aller-Retour".lower():
    prix_base *= 2
    
if age < 12:
    reduction = prix_base * 0.5
    
    
if age >=60:
    reduction = prix_base * 0.3
    

prix_final = prix_base - reduction

print("Nom : ", nom)
print("Distance : ", distance, " km")
print("Type de trajet : ", type.lower())
print("Type de trajet EN MAJUSCULE : ", type.upper().strip())
print("Prix avant reduction : ", prix_base, " €")
print("montant de la réduction  : ", reduction, " €")
print("Prix final : ", prix_final, " €")


