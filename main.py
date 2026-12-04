
taches = []

while True:
    print("\n===== GESTION DES TACHES =====")
    print("1. Ajouter une tâche")
    print("2. Afficher les tâches")
    print("3. Rechercher une tâche")
    print("4. Modifier une tâche")
    print("5. Supprimer une tâche")
    print("6. Marquer comme terminée")
    print("0. Quitter")

    choix = input("Votre choix : ")

    if choix == "1":
        titre = input("Titre : ")
        if titre.strip() != "":
            taches.append({"titre": titre, "terminee": False})
            print("Tâche ajoutée avec succès.")
        else:
            print("Titre vide interdit.")


def supprimer_tache():
    afficher_taches()

    if len(taches) == 0:
        return

    try:
        numero = int(input("Numéro de la tâche à supprimer : "))

        if numero < 1 or numero > len(taches):
            print("Erreur : numéro de tâche inexistant.")
            return

        confirmation = input(
            "Confirmer la suppression ? (oui/non) : "
                ).strip().lower()

        if confirmation in ("oui", "o"):
            taches.pop(numero - 1)
            print("Tâche supprimée avec succès.")
        else:
            for i, t in enumerate(taches):
                etat = "Terminée" if t["terminee"] else "À faire"
                print(i + 1, "-", t["titre"], "-", etat)

    elif choix == "3":
        mot = input("Mot-clé : ").lower()
        for i, t in enumerate(taches):
            if mot in t["titre"].lower():
                print(i + 1, "-", t["titre"])

    elif choix == "4":
        numero = int(input("Numéro de la tâche : "))
        if 1 <= numero <= len(taches):
            nouveau = input("Nouveau titre : ")
            if nouveau.strip() != "":
                taches[numero - 1]["titre"] = nouveau
                print("Tâche modifiée.")
        else:
            print("Numéro inexistant.")

    elif choix == "5":
        numero = int(input("Numéro de la tâche : "))
        if 1 <= numero <= len(taches):
            confirmation = input("Confirmer (o/n) : ")
            if confirmation.lower() == "o":
                taches.pop(numero - 1)
                print("Tâche supprimée.")
        else:
            print("Numéro inexistant.")

    elif choix == "6":
        numero = int(input("Numéro de la tâche : "))
        if 1 <= numero <= len(taches):
            taches[numero - 1]["terminee"] = True
            print("Tâche terminée.")
        else:
            print("Numéro inexistant.")

    elif choix == "0":
        print("Au revoir !")
        break

    else:
        print("Choix invalide.")
