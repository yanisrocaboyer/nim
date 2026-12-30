# Test en rapport avec la partie R&D de "Choose the player"

def choix_human(nbr_allumettes_restantes):
    """
    Demande à l'humain combien d'allumettes il veut retirer d'allumettes.
    :param nbr_allumettes_restantes (int): Nombre d'allumettes à retirer
    :cu: Le nombre d'allumettes à retirer doit être compris entre 1 et 3
    :return: Le nombre d'allumettes restantes
    """
    while True:
        remove = input("Combien d'allumettes souhaitez vous enlever ? ")
        try: 
            remove = int(remove)
            if remove >= 1 and remove <= 3:
                nbr_allumettes_restantes -= remove
                break
            else: 
                print("Veuillez enlever seulement 1 à 3 allumettes")
        except:
            print("Veuillez utiliser une valeur possible (1, 2 ou 3)")
    return nbr_allumettes_restantes 


print(choix_human(5))