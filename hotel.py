import csv
from reservation import Reservation
from client import Client
from chambre import ChambreStandard, ChambreLuxueuse


class Hotel:
    def __init__(self):
        self.chambres = []
        self.clients = []
        self.reservations = []

    def ajouter_client(self, client):
        self.clients.append(client)

    def ajouter_chambre(self, chambre):
        self.chambres.append(chambre)

    def reserver(self, client, chambre, nb_nuits, saison):
        reservation = Reservation(client, chambre, nb_nuits, saison)
        reservation.confirmer()
        self.reservations.append(reservation)
        return reservation

    def charger_reservations(self):
        """Charge les réservations depuis le fichier CSV."""
        try:
            with open("reservations.csv", "r") as fichier:
                reader = csv.reader(fichier)

                for ligne in reader:
                    nom_client, numero, type_chambre, nb_nuits, saison = ligne

                    # Création d'un client fictif
                    client = Client(0, nom_client, "email@inconnu.com")

                    # Création de la chambre selon le type
                    if type_chambre == "Standard":
                        chambre = ChambreStandard(int(numero), 100)
                    else:
                        chambre = ChambreLuxueuse(int(numero), 200)

                    # Création de la réservation
                    reservation = Reservation(
                        client,
                        chambre,
                        int(nb_nuits),
                        saison
                    )

                    self.reservations.append(reservation)

        except FileNotFoundError:
            print("Aucun fichier de réservation trouvé.")