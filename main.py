from hotel import Hotel
from chambre import ChambreStandard, ChambreLuxueuse
from client import Client
from exceptions import ChambreNonDisponibleException

if __name__=="__main__":
    hotel = Hotel()

    ch1 = ChambreStandard(101, 100)
    ch2 = ChambreLuxueuse(201, 200)

    client1 = Client(1, "Ali Ndiaye", "ali@gmail.com")
     # Ajout des chambres et du client à l hotel
    hotel.ajouter_chambre(ch1)
    hotel.ajouter_chambre(ch2)
    hotel.ajouter_client(client1)

    try:
        # Réservation d'une chambre standard
        reservation1 = hotel.reserver(client1, ch1, 3, "haute")
        



        # cette ligne sert a tester l erreur avec une reseervaion deja realisee : impossible
        # reservation2 = hotel.reserver(client1, ch1, 2, "basse")


        # Génération de la facture
        print(reservation1.generer_facture())

        # Sauvegarde dans le fichier CSV
        reservation1.sauvegarder()

        # Tentative de double réservation
        hotel.reserver(client1, ch1, 2, "basse")
        
    except ChambreNonDisponibleException as e:
        print("Erreur: ", e)

    # chargement des reservations sauvegardees
    hotel.charger_reservations()
    
    print(f"Nombre de reservations chargees : {len(hotel.reservations)}")
