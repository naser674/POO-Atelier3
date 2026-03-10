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
            # Création du parc (capacité 3)
            parc = Parc(1, "Toronto-Downtown", 3)