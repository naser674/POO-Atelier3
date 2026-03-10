class voiture:

    def __init__(self, matricule, marque, couleur):
        self.matricule = matricule
        self.marque = marque
        self.couleur = couleur

        def afficherInformations(self):
            print("Matricule:", self.matricule)
            print("Marque:", self.marque)
            print("Couleur:", self.couleur)
class Parc:

    def __init__(self, id, adresse, capacite):
        self.id = id
        self.adresse = adresse
        self.capacite = capacite
        self.listeVoitures = []

    def entrerVoiture(self, voiture):
        if len(self.listeVoitures) >= self.capacite:
            print("Le parc est plein")
            return

        self.listeVoitures.append(voiture)
        print("Voiture ajoutée au parc")
    def sortirVoiture(self, voiture):

        if voiture not in self.listeVoitures:
            print("Cette voiture n'est pas dans le parc")
            return

        self.listeVoitures.remove(voiture)
        print("Voiture retirée du parc")

        print("Places libress :", self.calculerNbrPlacesLibres())

        def calculerNbrPlacesLibres(self):
            return self.capacite - len(self.listeVoitures)

        def main():
            parc = Parc(1, "Toronto-Downtown", 3)
            v1 = voiture("WX1 Y32", "Toyota Yaris", "Rouge")
            v2 = voiture("BB3 SZ6", "Honda Civic", "Noir")
            v3 = voiture("C7D P89", "Porche", "Blanc")
            print("---- Entrée des voitures ----")
            parc.entrerVoiture(v1)
            parc.entrerVoiture(v2)
            parc.entrerVoiture(v3)
            print("Places libres:", parc.calculerNbrPlacesLibres())
            print("\n---- Sortie d'une voiture ----")
            parc.sortirVoiture(v2)
            print("Places libres restantes:", parc.calculerNbrPlacesLibres())

            if __name__ == "__main__":
                main()
