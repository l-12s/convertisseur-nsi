from tkinter import *
from tkinter.messagebox import *
from math import*

root = Tk() # initialisation du module tkinter

taille = (root.winfo_screenwidth(), root.winfo_screenheight()) # récupère la taille de l'écran (inutile)
root.geometry(f"+{int(taille[0] * 0.05)}+{int(taille[1] * 0.05)}") # placement du coin supérieur gauche
root.title("Le meilleur covertiseur du monde") # titre de la fenêtre

## Il faut à présent un canevas pour pouvoir créer, dessiner ...
graphique = Canvas(root, width = taille[0] * 0.30, height = taille[1] * 0.75, bg = "#A9A9A9") # création
graphique.pack() # affichage du canevas

def conv_de_b_en_10(nb_en_base_b, base_nb):
    """transphorme une base b en base 10 par l'addition de la multiplication
    de chaques chiffre de droite a gauche par base du nombre puissance sa
    place dans la liste inversé de tous ces chiffres
    entrée: nb_en_base_b -> entier
    sortie: base_10 -> entier"""
    liste_a_m = []
    somme = 0
    for i in range(len(nb_en_base_b)): #creation de la liste de chaques chiffres
        liste_a_m = [int(convertion_lettre_et_chiffre(nb_en_base_b[i], 1))] + liste_a_m
##        print(liste_a_m)
    for i in range(len(nb_en_base_b)): #multiplication de chaques thermes par base_nb puissance indice de la position dans la liste
        liste_a_m[i] = liste_a_m[i] * (base_nb ** i)
##        print(liste_a_m)
    for carac in (liste_a_m):
        somme = somme + carac
    return somme

def convertion_lettre_et_chiffre(x, y):
    """ convertis chaques chiffres en lettres et inversements si y=1 cela renvoie obligatoirement un chiffre sinon cela renvoie une lettre
        entrée: x -> entier ou chaine
        sortie: sortie indice compteur -> entier ou chaine"""
    compteur = 0
    lettres = list("abcdefghijklmnopqrstuvwxyz")
    chiffres = list(range(10, 37))
    if y == 1: #on veux un chiffre
        if x in lettres:
            while x != lettres[compteur]:
                    compteur = compteur + 1
            return chiffres[compteur]
        else:
            return x
    else: #on veux une lettre
        if x in chiffres:
            while x != chiffres[compteur]:
                    compteur = compteur + 1
            return lettres[compteur]
        else:
            return x

def conv_de_10_en_b(nb_en_base_10, base_souhaite):
    """transphorme une base 10 en base b par dividion successive
    entrée: nb_en_base_10 -> entier
    sortie: base_b -> entier"""
    liste_des_chiffres_souhaiter = []
    base_b = ""
    dividende = nb_en_base_10
    reste = 0
    while dividende != 0:
        reste = dividende % base_souhaite
        dividende = dividende // base_souhaite
        liste_des_chiffres_souhaiter = [reste] + liste_des_chiffres_souhaiter
    for i in range(len(liste_des_chiffres_souhaiter)):
        liste_des_chiffres_souhaiter[i] = convertion_lettre_et_chiffre(liste_des_chiffres_souhaiter[i], 0)
    for carac in liste_des_chiffres_souhaiter:
        base_b = base_b + str(carac)
    return base_b

def clic_bouton():
    """ Récupère la valeur entrée dans 'entree' et 'entree_base', la convertie en la base de 'sortie_base',
        Affiche la valeur dans le champ 'sorti'
        Entrée : aucune.
        Sortie : aucune. """
    valeur_nombre = entree.get() # on récupère la valeur entrée
    valeur_base = int(entree_base.get()) # on récupère la valeur de la base d'entrée
    valeur_base_sortie = int(sortie_base.get()) # on récupère la valeur de la base de sortie (celle dans laquel on doit convertir)
    b_en_10 = conv_de_b_en_10(valeur_nombre, valeur_base)
    base_b = conv_de_10_en_b(b_en_10, valeur_base_sortie)
    entree.delete(0, len(valeur_nombre)) # on vide le champ d'entrée
    entree_base.delete(0, len(entree_base.get()))
    sortie_base.delete(0, len(sortie_base.get()))
    showinfo(title = None, message = base_b)
    return None

## Création du bouton, avec le texte, la taille, la fonction exécutée SANS PARAMETRE !
mon_bouton = Button(graphique, text = "Validation", width = 15, height = 2, command = clic_bouton) # création
graphique.create_window((taille[0] * 0.3)/2, 500, window = mon_bouton) # on place le bouton sur le canevas

graphique.create_text((taille[0] * 0.3)/2, 180, text = "Nombre d'entrée :") # statique

entree = Entry(graphique)                                               #création du champ d'entrée pour le nombre initial
graphique.create_window((taille[0] * 0.3)/2, 200, window = entree)

graphique.create_text((taille[0] * 0.3)/2, 240, text = "base d'entrée :") # statique

entree_base = Entry(graphique)                                         #création du champ d'entrée pour la base d'entrée
graphique.create_window((taille[0] * 0.3)/2, 260, window = entree_base)

graphique.create_text((taille[0] * 0.3)/2, 300, text = "base de sortie :")

sortie_base = Entry(graphique)                                         #création du champ d'entrée pour la base d'entrée
graphique.create_window((taille[0] * 0.3)/2, 320, window = sortie_base)







root.mainloop() # boucle obligatoire pour exécuter le module tkinter.
                # doit être la dernière ligne du code !