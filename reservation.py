from abc import ABC, abstractmethod
import csv
from exceptions import ChambreNonDisponibleException


# Interface Facturable
class Facturable(ABC):

    @abstractmethod
    def generer_facture(self):
        pass


# Classe Reservation
class Reservation(Facturable):
    def __init__(self, client, chambre, nb_nuits, saison):
        self.client = client
        self.chambre = chambre
        self.nb_nuits = nb_nuits
        self.saison = saison

    def confirmer(self):
        if not self.chambre.est_disponible():
            raise ChambreNonDisponibleException("Chambre déjà occupée")

        self.chambre.marquer_indisponible()
        print("Réservation confirmée")

    def generer_facture(self):
        # Vérifier si la chambre est standard ou luxueuse
        if self.chambre._type == "Standard":
            montant = self.chambre.calculer_prix(
                self.nb_nuits,
                self.saison == "haute"
            )
        else:
            montant = self.chambre.calculer_prix(self.nb_nuits)

        return (
            f"Facture de {self.client._nom}\n"
            f"Chambre : {self.chambre._numero}\n"
            f"Type : {self.chambre._type}\n"
            f"Nuits : {self.nb_nuits}\n"
            f"Saison : {self.saison}\n"
            f"Montant : {montant}€"
        )

    def sauvegarder(self):
        with open("reservations.csv", "a", newline="") as fichier:
            writer = csv.writer(fichier)
            writer.writerow([
                self.client._nom,
                self.chambre._numero,
                self.chambre._type,
                self.nb_nuits,
                self.saison
            ])