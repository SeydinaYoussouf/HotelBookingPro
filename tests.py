import unittest
from chambre import ChambreStandard
from client import Client
from reservation import Reservation
from exceptions import ChambreNonDisponibleException


class TestReservation(unittest.TestCase):

    def test_calcul_prix_standard(self):
        chambre = ChambreStandard(101, 100)
        prix = chambre.calculer_prix(2, saison_haute=True)
        self.assertEqual(prix, 240.0)

    def test_double_reservation(self):
        chambre = ChambreStandard(101, 100)
        client = Client(1, "Ali", "ali@gmail.com")

        reservation1 = Reservation(client, chambre, 2, "basse")
        reservation1.confirmer()

        reservation2 = Reservation(client, chambre, 1, "basse")

        with self.assertRaises(ChambreNonDisponibleException):
            reservation2.confirmer()


if __name__ == "__main__":
    unittest.main()
