from abc import ABC, abstractmethod

# Classe abstraite Chambre
class Chambre(ABC):
    def __init__(self, numero, type_chambre, prix_base, est_disponible=True):
        self._numero = numero
        self._type = type_chambre
        self._prix_base = prix_base
        self._est_disponible = est_disponible

    def est_disponible(self):
        return self._est_disponible

    def marquer_indisponible(self):
        self._est_disponible = False

    def marquer_disponible(self):
        self._est_disponible = True

    @abstractmethod
    def calculer_prix(self, nb_nuits):
        pass


# Sous-classe ChambreStandard
class ChambreStandard(Chambre):
    def __init__(self, numero, prix_base, est_disponible=True):
        super().__init__(numero, "Standard", prix_base, est_disponible)

    def calculer_prix(self, nb_nuits, saison_haute=False):
        prix = self._prix_base * nb_nuits

        # Supplément de 20% en saison haute
        if saison_haute:
            prix *= 1.20

        return round(prix, 2)


# Classe ServiceSpa
class ServiceSpa:
    def __init__(self, spa_inclus=True, petit_dejeuner=True):
        self.spa_inclus = spa_inclus
        self.petit_dejeuner = petit_dejeuner


# Sous-classe ChambreLuxueuse
class ChambreLuxueuse(Chambre, ServiceSpa):
    def __init__(self, numero, prix_base, est_disponible=True,
                 spa_inclus=True, petit_dejeuner=True):

        Chambre.__init__(self, numero, "Luxueuse", prix_base, est_disponible)
        ServiceSpa.__init__(self, spa_inclus, petit_dejeuner)

    def calculer_prix(self, nb_nuits):
        # Supplément fixe de 50€ par nuit
        prix = (self._prix_base + 50) * nb_nuits
        return round(prix, 2)