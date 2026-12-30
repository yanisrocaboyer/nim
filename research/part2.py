# Test en rapport avec la partie R&D de "Choose the player"

def choisir_depart():
    """
    Demande à l'humain s'il veut commencer. Renvoie 'Human' si l'humain commence ou 'Ordi' sinon. 
    :return: (str) 'Human' ou 'Ordi'
    """
    choice = input("Voulez-vous commencer (o/n) ? ")
    if choice=="o":
        res="Human"
    elif choice=="n":
        res="Ordi"
    else:
        res = choisir_depart()
    return res

print(choisir_depart())