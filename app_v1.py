from modeles import Utilisateur
from gestionnaire import Gestionnaire
 
 
def main():
    gestion = Gestionnaire()
    demandeur = Utilisateur(1, "Massaer")
    responsable = Utilisateur(2, "Ngouille", "responsable")
    while True:
        print("\n1 Créer | 2 Lister | 3 Rechercher")
        print("4 Affecter | 5 Clôturer | 0 Quitter")
        choix = input("Choix : ").strip()
        try:
            if choix == "0":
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
            elif choix in ("3", "4", "5"):
                identifiant = int(input("Identifiant : "))
                if choix == "3":
                    print(gestion.obtenir(identifiant))
                elif choix == "4":
                    gestion.affecter(identifiant, responsable)
                    print("Affectation effectuée")
                else:
                    gestion.cloturer(identifiant)
                    print("Clôture effectuée")
            else:
                print("Choix invalide")
        except ValueError as erreur:
            print(f"Erreur : {erreur}")
 
 
if __name__ == "__main__":
    main()