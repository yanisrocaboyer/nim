def changer_joueur(joueur_en_cours):
    """
    Renvoie le prochain joueur
    :param joueur_en_cours: (str) Joueur en cours
    :cu: joueur_en_cours doit être soit 'Human' soit 'Ordi'
    :return: `Human` ou `Ordi`
    Exemples:
    >>> changer_joueur("Human")
    'Ordi'
    >>> changer_joueur("Ordi")
    'Human'
    >>> changer_joueur("Bla")
    Traceback (most recent call last):
    ...
    AssertionError: joueur_en_cours doit être soit 'Human' soit 'Ordi'
    >>> changer_joueur(5)
    Traceback (most recent call last):
    ...
    AssertionError: joueur_en_cours doit être une string
    """
    assert type(joueur_en_cours) == str, "joueur_en_cours doit être une string"
    assert joueur_en_cours in ['Human','Ordi'], "joueur_en_cours doit être soit 'Human' soit 'Ordi'"
    choice = {"Human":"Ordi", "Ordi":"Human"}
    return choice[joueur_en_cours]

if __name__ == "__main__":
    import doctest
    doctest.testmod(verbose=True)