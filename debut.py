import random
Valeurs = [2,3,4,5,6,7,8,9,10,"V","D","R","AS"]
Couleur = ["Carreau","Coeur", "Trefle" , "Pique"] 

deck = []  

for i in Valeurs:
    for j in Couleur:
        deck.append(str(i) + " " + j) 
random.shuffle(deck)

main_joueur = []
main_dealer = []

for i in range (2) : 
    main_dealer.append(deck.pop())
    main_joueur.append(deck.pop())

print(main_dealer)
print(main_joueur)

while True:
    rajouter = input("Veux-tu une carte ? (oui/non) ")
    if rajouter == "oui":
        main_joueur.append(deck.pop())
        print("Ta main :", main_joueur)
    else:
        break

def calculer_points(main):
    total = 0
    for carte in main:
        valeur = carte.split()[0] 
        if valeur in ["V", "D", "R"]:
            total += 10
        elif valeur == "AS":
            total += 11
        else:
            total += int(valeur)
    return total

print(calculer_points(main_joueur))

points_joueur = calculer_points(main_joueur)
points_dealer = calculer_points(main_dealer)

print("Tes points :", points_joueur)
print("Points dealer :", points_dealer)

while calculer_points(main_dealer) < 17:
    main_dealer.append(deck.pop())
    print("Le dealer pioche :", main_dealer)

if points_joueur > 21:
    print("T'as dépassé 21, tu perds ")
elif points_dealer > 21:
    print("Le dealer dépasse 21, tu gagnes ")
elif points_joueur > points_dealer:
    print("Tu gagnes ")
elif points_joueur == points_dealer:
    print("Égalité ")
else:
    print("Le dealer gagne ")



