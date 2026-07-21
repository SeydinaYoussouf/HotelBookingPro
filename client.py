class Client:
    def __init__(self, id_client, nom, email):
        self._id = id_client
        self._nom = nom
        self._email = email

    def presentation(self):
        print(f"Client: {self._nom} ")
        print(f"Email: {self._email} ")