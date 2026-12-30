# Recherche et développement 

Ce document a pour but de montrer quelles recherches ont étaient faites pour arriver à bout du programme.

### Rappel des consignes du jeu
Le jeu de nim est un jeu qui se joue avec des allumettes, celui se joue avec deux joueurs (dans notre cas un humain et un ordinateur), à chaque tour, le joueur qui doit jouer doit prendre 1, 2 ou 3 allumettes, celui qui prend la dernière allumette gagne (ou perd, mais dans notre cas il gagnera).

## Comment gagner à coup sûr ? 
### 28/12/26

On sait donc que pour gagner qu'on soit celui qui retire la dernière allumente, voyont donc plusieurs situations pour voir comment gagner à coup sûr:
> Note un `I` correspond à une allumente

1) Avec 4 allumettes

`I I I I`

Pour gagner il faudrait donc être le joueur n°2 vu que l'on sait que peut importe le nombre d'allumettes retirée (1/2/3) il ne pourra pas retiré la dernière et que nous aurons nous la possibilité de retiré la dernière allumete (vu qu'il en restera soit une, soit deux, soit trois)

### Exemple:

`I I I I` <br>
L'adversaire prendre une allumette <br>
-> `I I I`

On prend les trois dernières allumettes <br>
-> `Aucune allumette restante` 

On peut donc gagner en prenant à chaque fois `4-xA` (`xA` étant le nombre d'allumettes retirer par notre adversaire).

2) Avec 5 allumettes

`I I I I I`

Contrairement à la situation 2, pour gagner il faudrait jouer en premier et retirer qu'une seule allumette, cela nous permettrait de revenir au cas de la première situation où notre adversaire ne peut pas retirer assez d'allumette pour être le dernier et où nous on pourra juste après. 

### Exemple:

On prend une allumette <br>
-> `I I I I`

L'adversaire prend deux allumettes <br>
-> `I I`

On prend les deux dernières allumettes <br>
-> `Aucune allumette restante` 

On peut donc gagner en prenant au premier coup une allumette puis comme tout à l'heure au deuxième coup `4-xA`. 

3) Avec 8 allumettes

`I I I I I I I I`

On se retrouve ici avec un cas différent des autres situations, voyont voir ce qui est plus judicieux, <br>
-> si l'on commence prennont 2 allumettes, il nous reste: `I I I I I I`, notre adversaire peut donc prendre 1 à 3 allumettes, admettons qu'il en prenne 2 il nous reste donc `I I I I` et on se retrouve à la situation 1 et donc on perdra. S'il en prend 1 ou 3 alors il suffit soit de se ramener à la situation 1 soit de prendre ce qu'il reste, mais en admettons que notre adversaire soit intelligent, il prendra à coup sûr deux allumetes et nous perdrons, donc prendre 2 allumettes au début n'est pas la bonne solution. Voyons avec une, avec une il nous restera: `I I I I I I I`, il pourra donc prendre 1 à 3 allumettes, dans le cas qu'il en prend 1 on se retrouve dans le cas où si on prend 2 allumettes juste après on gagne, s'il en prend 2 il nous restera: `I I I I I`, on peut donc en prendre une après pour se retrouver dans le cas de la situation 1 et gagner, enfin s'il en prend 3 alors il restera 4 allumettes et la perte est assuré à coup sûr. Finisons donc avec le cas qu'on commence à prendre avec 3 allumettes, on aura alors `I I I I I`, si notre adversaire prend une seule allumette alors on perdre (sitaution 1) sinon on gagnera. En résumé, en considérant notre adversaire comme intelligent, si l'on commence, on perdra à coup sûr. <br>
-> On a donc vu que commencer n'est pas la meilleur des solutions pour gagner, en reprenant la logique vu juste au dessus essayons de déterminer comment un programme pourrait gagner à coup sûr, sachant que notre but sera toujours de ramener à un cas où notre adversaire a devant lui 4 allumettes. <br>
> `x ` est le nombre d'allumettes restantes <br>
> `xA` est le nombre d'allumettes retirées par l'adversaire <br>
> `xB` est le nombre d'allumettes que l'ont retires

1. 1er tour de l'adversaire:
`8-xA`

2. Notre tour sera donc `x - xB` où: 
- `xB = x - 3` si `xA = 1`
- `xB = x - 2` si `xA = 2`
- `xB = x - 1` si `xA = 3` <br>
-> On ramène le nombre d'allumettes à 4

3. 2ème tour de l'adversaire:
- `x - xA`

4. Notre deuxième tour sera donc `x-xB` où:
- `xB = x` (soit le nombre d'allumettes restantes)

Bon, on a vu des cas précis, où le nombre de départ est sois 4, soit 5 soit 8, mais comment faire avec d'autre ? 

Déjà, on sait que si l'on commence avec un nombre pair (Avec l'exemple de 4 et 8) il ne vaux mieux pas commencer en premier, avec un nombre impaire il vaux mieux commencer et ramener le nombre d'allumette à un nombre paire, hors si l'on commence par exemple avec 6 allumettes il vaudrait mieux commencer et se retrouver à 4 allumettes pour faire perdre adversaire, de même avec 7 et 5 allumettes, donc il ne serait pas question de nombre pair mais plutôt d'un nombre qui est multiple de 4, car par la même logique il vaudrait mieux commencer si le nombre d'allumettes de départ est de 10 (nombre pair) pour se ramener à 8 et de même par exemple avec 14 où il faudrait se ramener à 12. En bref, le mieux est de se ramener à un nombre qui est multiple de 4. 

Nous allons donc à présent essayer de voir comment on pourrait gagner à chaque coup (en admettant que l'ordinateur choisit le joueur de départ pour le moment)

> Note: Dans le programme finit, ce sera l'humain qui choisira le joueur de départ.

Comment choisir le joueur de départ ? 
- Si le nombre est un multiple de 4 (`nbr_allumettes%4 == 0`) alors notre joueur de départ sera l'humain
- Sinon ce sera l'ordinateur qui jouera en premier

Nous pouvons donc traduire cela en Python en:

```py
# nbr_allumettes est notre valeur de départ
if nbr_allumettes%4 == 0: 
    res = "L'humain commence"
else:
    res = "L'ordinateur commence"
```

Quelle action faire ensuite ?
- Si `nbr_allumettes < 4` alors prendre `nbr_allumettes`
- Si `nbr_allumettes > 4` et que `nbr_allumettes%4 != 0` (dans notre cas, ce sera toujours non égale à 0 donc on ne vérifira pas) alors réduire le nombre d'allumette pour que `nbr_allumettes%4 == 0`

Cela donne donc en Python:

```py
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
```

En écrivant donc un programme pour jouer au jeu avec un choix de joueur de départ par l'ordinateur, on a donc:
```py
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
                remove = 1
                while True:
                    if (nbr_allumettes-remove)%4 == 0:
                        break
                    else:
                        remove += 1
                nbr_allumettes -= remove
                player = "Human"
    if player == "Human":
        print("Vous avez gagner !")
    else:
        print("L'ordinateur a gagné !")
```

Vous pouvez voir le programme [ici](/research/part1.py)

## Choisir le joueur de départ

### 30/12/26

On sait donc comment gagner à coup sûr, revenons maintenant au projet en suivant les consignes. 

D'abord, on nous demande de créer une fonction `choisir_depart()` pour demander à l'humain qui commence, avec comme choix "o" ou "n" (si il donne une autre réponse on lui repose la question).

On peut donc définir cette fonction par:
```py
def choisir_depart():
    """
    Demande à l'humain s'il veut commencer. Renvoie 'Human' si l'humain commence ou 'Ordi' sinon. 
    :return: (str) 'Human' ou 'Ordi'
    """
    while True:
        choice = input("Voulez-vous commencer (o/n) ? ")
        if choice=="o":
            res="Human"
            break
        elif choice=="n":
            res="Ordi"
            break
    return res
```

Exemples:
```py
>>> choisir_depart()
Voulez-vous commencer (o/n) ? o
'Human'
>>> choisir_depart()
Voulez-vous commencer (o/n) ? o
'Ordi'
>>> choisir_depart()
Voulez-vous commencer (o/n) ? bla
Voulez-vous commencer (o/n) ? bwah
Voulez-vous commencer (o/n) ? o
'Human'
```

Vous pouvez voir le programme [ici](/research/part2.py)

## Choix de l'humain

Pour ce qu'il en est du choix de l'humain, on lui demande combien d'allumette il veut retiré, on a déjà un début de code fait dans la [partie 1](/research/part1.py)

```py
if player == "Human":
    remove = int(input("Allumettes à retirées: "))
    if remove >= 1 and remove <= 3:
        nbr_allumettes -= remove
        if nbr_allumettes > 0:
            player = "Ordi"
    else:
        print("Veuillez retirer seulement 1 à 3 allumettes")
```

Mais ici, il nous est demandé de faire ce choix avec une fonction `choix_human` qui prend le paramètre `nbr_allumettes_restantes`, on a donc:

```py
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
```

Vous pouvez voir le programme [ici](/research/part3.py)

## Choix de l'ordinateur

On a déjà un début de code dans la [partie 1](/research/part1.py) pour le choix de l'ordinateur, maintenant il faut l'adapter pour que lui aussi soit dans une fonction et qu'il génère aussi un nombre d'allumettes aléatoire à retiré s'il ne peut pas retirer assez pour qu'il reste un multiple de 4. On utilisera donc la lib `random` avec `random.randint(1,3)` (1 le minimum, 3 le maximum)

On va donc avoir:

```py
import random
def choix_ordi(nbr_allumettes_restantes):
    """
    Demande à l'ordi combien d'allumettes il veut retirer d'allumettes.
    :param nbr_allumettes_restantes (int): Nombre d'allumettes à retirer
    :return: Le nombre d'allumettes restantes
    """
    if nbr_allumettes_restantes < 4:
        nbr_allumettes_restantes -= nbr_allumettes_restantes
    else:
        if nbr_allumettes_restantes%4==0:
            nbr_allumettes_restantes-=random.randint(1,3)
        else:
            remove = 1
            while True:
                if (nbr_allumettes_restantes-remove)%4 == 0:
                    break
                else:
                    remove += 1
            nbr_allumettes_restantes -= remove
    return nbr_allumettes_restantes 
```

Vous pouvez voir le programme [ici](/research/part4.py)

Exemples:

Avec 
```python
print(choix_ordi(9))
print(choix_ordi(12))
print(choix_ordi(3))
```

On a eu comme résultat:
![Exemple Partie 4](research/img/part4ex.png)

On remarque que le deuxième résultat est différent vu qu'il s'agit d'un multiple de quatre au départ et qu'on retire aléatoirement entre 1 et 3 allumettes. 

## Choix du prochain joueur 

On détermine ensuite quel joueur sera le prochain, pour cela on utilisera la fonction `changer_joueur()` qui prend le paramètre `joueur_en_cours`, on a donc:

```py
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
```

Vous pouvez voir le programme [ici](/research/part5.py)

## Affichage

Enfin, il faut gérer l'affichage, on va avoir trois fonctions distrinct pour cela,
- `afficher_depart()` -> Affiche le joueur qui joue et le nombre d'allumettes restantes
```py
def afficher_depart(joueur_en_cours, nbr_allumettes_restantes):
    """
    Affiche le joueur qui commence et le nombre d'allumettes restantes
    :param joueur_en_cours: (str) Joueur en cours
    :param nbr_allumettes_restantes: (int) Nombre d'allumettes restantes
    :cu: joueur_en_cours doit être soit 'Ordi' soit 'Human' et nbr_allumettes_restantes >= 0
    :return: None
    """
    assert type(joueur_en_cours) == str, "joueur_en_cours doit être une string"
    assert joueur_en_cours in ["Human","Ordi"], "joueur_en_cours doit être soit 'Human' soit 'Ordi'"
    assert type(nbr_allumettes_restantes) == int, "nbr_allumettes_restantes doit être un int"
    assert nbr_allumettes_restantes >= 0, "nbr_allumettes_restantes >= 0"
    print(f"{joueur_en_cours} joue avec {nbr_allumettes_restantes} allumettes")
```
- `afficher_coup()` -> Affiche le coup du joueur qui joue
```py
def afficher_coup(joueur_en_cours, nbr_allumettes_a_retirer):
    """
    Affiche le coup du joueur
    :param joueur_en_cours: (str) Joueur en cours
    :param nbr_allumettes_a_retirer: (int) Nombre d'allumettes retirées
    :cu: joueur_en_cours doit être soit 'Ordi' soit 'Human' et nbr_allumettes_a_retirer >= 0
    :return: None
    """
    assert type(joueur_en_cours) == str, "joueur_en_cours doit être une string"
    assert joueur_en_cours in ["Human","Ordi"], "joueur_en_cours doit être soit 'Human' soit 'Ordi'"
    assert type(nbr_allumettes_a_retirer) == int, "nbr_allumettes_a_retirer doit être un int"
    assert nbr_allumettes_a_retirer >= 0, "nbr_allumettes_a_retirer >= 0"
    print(f"{joueur_en_cours} a retiré {nbr_allumettes_a_retirer}")
```
- `afficher_victoire()` -> Affiche qui a gagné
```py
def afficher_victoire(joueur_en_cours):
    """
    Affiche qui a gagné
    :param joueur_en_cours: (str) Joueur qui a gagné
    :cu: joueur_en_cours doit être soit 'Ordi' soit 'Human'
    :return: None
    """
    assert type(joueur_en_cours) == str, "joueur_en_cours doit être une string"
    assert joueur_en_cours in ["Human","Ordi"], "joueur_en_cours doit être soit 'Human' soit 'Ordi'"
    print(f"{joueur_en_cours} a gagné !")
```

Vous pouvez voir le programme [ici](/research/part6.py)

Voilà ! On a toute les fonctions nécéssaires pour construire le programme, plus qu'à adapter !

> 
