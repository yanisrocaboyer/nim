# Test en rapport avec la partie de recherche et développement de "Comment gagner à coup sûr ?"

def choice_player(nbr_allumettes):
    if nbr_allumettes%4 == 0: 
        res = "Human"
    else:
        res = "Ordi"
    return res

def play(nbr_allumettes):
    player = choice_player(nbr_allumettes)
    tour = 0
    while nbr_allumettes != 0:
        tour += 1
        print("---")
        print(f"Tour {tour} - Joueur: {player}")
        print(f"Allummettes restantes: {nbr_allumettes}")
        if player == "Human":
            print("")
            remove = int(input("Allumettes à retirées: "))
            if remove >= 1 and remove <= 3:
                nbr_allumettes -= remove
                if nbr_allumettes > 0:
                    player = "Ordi"
            else:
                print("Veuillez retirer seulement 1 à 3 allumettes")
        else:
            if nbr_allumettes < 4:
                nbr_allumettes -= nbr_allumettes
            else:
                notmult4 = True
                remove = 1
                while notmult4:
                    if (nbr_allumettes-remove)%4 == 0:
                        notmult4=False
                    else:
                        remove += 1
                nbr_allumettes -= remove
                player = "Human"
    if player == "Human":
        print("Vous avez gagner !")
    else:
        print("L'ordinateur a gagné !")

play(15)