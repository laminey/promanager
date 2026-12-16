from contextlib import closing
from .base import ouvrir, initialiser
from .depot import DepotDemandes
 
 
def menu(gestion):
    demandeur = gestion.utilisateur(1)
    responsable = gestion.utilisateur(2)

    for demande in gestion.ouvertes():
        print(demande.titre, demande.demandeur.nom)
   
    while True:
        print("\n1 Créer | 2 Lister | 3 Rechercher")
        print("4 Affecter | 5 Clôturer | 0 Quitter")
        choix = input("Choix : ").strip()
        try:
            if choix == "0":
                print("Au revoir")
                break
            elif choix == "1":
                titre = input("Titre : ")
                priorite = input("Priorité : ")
                print(gestion.creer(titre, demandeur, priorite))
            elif choix == "2":
                for demande in gestion.lister():
                    print(demande)
                if not gestion.lister():
                    print("Aucune demande")
            elif choix in ("3", "4", "5", "6"):
                identifiant = int(input("Identifiant : "))
                if choix == "3":
                    print(gestion.obtenir(identifiant))
                elif choix == "4":
                    gestion.affecter(identifiant, responsable)
                    print("Affectation effectuée")
                elif choix == "5":
                    gestion.cloturer(identifiant)
                    print("Clôture effectuée")
                else:
                    if input("Confirmer (oui/non) : ") == "oui":
                        gestion.supprimer(identifiant)
                        print("Suppression effectuée")     
            else:
                print("Choix invalide")
        except ValueError as erreur:
            print(f"Erreur : {erreur}")
 
def main():
    with closing(ouvrir()) as db:
        initialiser(db)
        menu(DepotDemandes(db))
 
if __name__ == "__main__":
    main()