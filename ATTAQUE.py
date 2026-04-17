class Attaque:
    def __init__(self, nom, type, puissance):
        self.nom = nom
        self.type = type
        self.puissanceMax = 20
        if puissance > self.puissanceMax:
            print(f"Puissance de l'attaque {self.nom} trop élevée, elle a été réduite à 20")
            self.puissance = self.puissanceMax
        else :
            self.puissance = puissance


