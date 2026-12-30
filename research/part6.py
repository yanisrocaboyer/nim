def afficher_depart(joueur_en_cours, nbr_allumettes_restantes):
    """
    Affiche le joueur qui commence et le nombre d'allumettes restantes
    :param joueur_en_cours: (str) Joueur en cours
    :param nbr_allumettes_restantes: (int) Nombre d'allumettes restantes
    :cu: joueur_en_cours doit être soit 'Ordi' soit 'Human' et nbr_allumettes_restantes >= 0
    :return: None
    """
    assert type(joueur_en_cours) == int, "joueur_en_cours doit être une string"
    assert joueur_en_cours in ["Human","Ordi"], "joueur_en_cours doit être soit 'Human' soit 'Ordi'"
    assert type(nbr_allumettes_restantes) == int, "nbr_allumettes_restantes doit être un int"
    assert nbr_allumettes_restantes >= 0, "nbr_allumettes_restantes >= 0"
    print(f"{joueur_en_cours} joue avec {nbr_allumettes_restantes} allumettes")

def afficher_coup(joueur_en_cours, nbr_allumettes_a_retirer):
    """
    Affiche le coup du joueur
    :param joueur_en_cours: (str) Joueur en cours
    :param nbr_allumettes_a_retirer: (int) Nombre d'allumettes retirées
    :cu: joueur_en_cours doit être soit 'Ordi' soit 'Human' et nbr_allumettes_a_retirer >= 0
    :return: None
    """
    assert type(joueur_en_cours) == int, "joueur_en_cours doit être une string"
    assert joueur_en_cours in ["Human","Ordi"], "joueur_en_cours doit être soit 'Human' soit 'Ordi'"
    assert type(nbr_allumettes_a_retirer) == int, "nbr_allumettes_a_retirer doit être un int"
    assert nbr_allumettes_a_retirer >= 0, "nbr_allumettes_a_retirer >= 0"
    print(f"{joueur_en_cours} a retiré {nbr_allumettes_a_retirer}")

def afficher_victoire(joueur_en_cours):
    """
    Affiche qui a gagné
    :param joueur_en_cours: (str) Joueur qui a gagné
    :cu: joueur_en_cours doit être soit 'Ordi' soit 'Human'
    :return: None
    """
    assert type(joueur_en_cours) == int, "joueur_en_cours doit être une string"
    assert joueur_en_cours in ["Human","Ordi"], "joueur_en_cours doit être soit 'Human' soit 'Ordi'"
    print(f"{joueur_en_cours} a gagné !")
