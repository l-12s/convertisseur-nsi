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
        print(liste_a_m)
    for i in range(len(nb_en_base_b)): #multiplication de chaques thermes par base_nb puissance indice de la position dans la liste
        liste_a_m[i] = liste_a_m[i] * (base_nb ** i)
        print(liste_a_m)
    for carac in (liste_a_m):
        somme = somme + carac
    return somme

def convertion_lettre_et_chiffre(x, y):
    """ convertis chaques chiffres en lettres et inversements si y=1 cla renvoie obligatoirement un chiffre sinon cela renvoie une lettre
        entrée: x -> entier ou chaine
        sortie: sortie indice compteur -> entier ou chaine"""
    compteur = 0
    lettres = ["a", "b", "c", "d", "e", "f", "g", "h", "i", "j", "k", "l", "m", "n", "o", "p", "q", "r", "s", "t", "u", "v", "w", "x", "y", "z"]
    chiffres = [10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36]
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

def corp():
    b_en_10 = conv_de_b_en_10(input("veuiller renseigner votre nombre: "), int(input("Veuiller renserigner la base de voter nombre: ")))
    base_b = conv_de_10_en_b(b_en_10, int(input("Veuiller renseigner la base souhaier: ")))
    print(base_b)


while not input("presser 'entrée' pour continuer ou espace pour terminer") == " ":
    corp()




test hgdkjsikcjobicdkjlk













