import random
import os

FICHIER_RECORD = "record.txt"


def choisir_difficulte():
    print("Choisis une difficulte :")
    print("1 - Facile (1 a 50)")
    print("2 - Normal (1 a 100)")
    print("3 - Difficile (1 a 200)")
    choix = input("Ton choix : ")
    if choix == "1":
        return 50
    elif choix == "3":
        return 200
    else:
        return 100


def lire_record():
    if os.path.exists(FICHIER_RECORD):
        f = open(FICHIER_RECORD, "r")
        record = int(f.read())
        f.close()
        return record
    return None


def sauvegarder_record(essais):
    f = open(FICHIER_RECORD, "w")
    f.write(str(essais))
    f.close()


def donner_indice(nombre_secret, essais):
    if essais == 5:
        if nombre_secret % 2 == 0:
            print("Indice : le nombre est pair")
        else:
            print("Indice : le nombre est impair")
    if essais == 10:
        debut = nombre_secret - 10
        fin = nombre_secret + 10
        print("Indice : le nombre est entre " + str(debut) + " et " + str(fin))


def jouer():
    print("=== Jeu du nombre secret ===")

    maximum = choisir_difficulte()
    nombre_secret = random.randint(1, maximum)
    essais = 0

    print("J'ai choisi un nombre entre 1 et " + str(maximum))

    record = lire_record()
    if record != None:
        print("Ton record est de " + str(record) + " essais")
    else:
        print("Pas encore de record !")

    gagne = False
    while gagne == False:
        reponse = input("Ton nombre : ")

        try:
            reponse = int(reponse)
        except:
            print("Entre un nombre entier")
            continue

        essais = essais + 1
        donner_indice(nombre_secret, essais)

        if reponse < 1 or reponse > maximum:
            print("Ce nombre n'est pas dans la plage")
        elif reponse < nombre_secret:
            print("C'est plus grand")
        elif reponse > nombre_secret:
            print("C'est plus petit")
        else:
            print("Bravo ! Trouve en " + str(essais) + " essais !")
            gagne = True

    if record == None or essais < record:
        print("Nouveau record !")
        sauvegarder_record(essais)
    else:
        print("Ton record reste a " + str(record) + " essais")


jouer()