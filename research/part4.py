# Test en rapport avec la partie R&D de "Choose the player"
import random
def choix_ordi(nbr_allumettes_restantes):
    """
    Demande à l'ordi combien d'allumettes il veut retirer d'allumettes.
    :param nbr_allumettes_restantes (int): Nombre d'allumettes à retirer
    :return: Le nombre d'allumettes restantes
    """
    if nbr_allumettes_restantes < 4:
        nbr_allumettes_restantes -= nbr_allumettes_restantes
    elif nbr_allumettes_restantes%4==0:
        nbr_allumettes_restantes-=random.randint(1,3)
    else:
        nbr_allumettes_restantes -= nbr_allumettes_restantes%4
    return nbr_allumettes_restantes 

print(choix_ordi(9))
print(choix_ordi(12))
print(choix_ordi(3))