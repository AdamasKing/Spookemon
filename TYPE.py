class Type:
    def __init__(self, nom, fort_contre, faible_contre):
        self.nom = nom
        self.fort_contre = fort_contre
        self.faible_contre = faible_contre

    # fonction qui regarde si le type allié est efficace sur le type ennemi
    def est_efficace(self, element_cible)->bool:
        return element_cible.nom == self.fort_contre

    # fonction qui regarde si le type allié est peu efficace sur le type ennemi
    def est_peu_efficace(self, element_cible)->bool:
        return element_cible.nom == self.faible_contre

    def multiplicateur(self, element_ennemi):
        if (self.est_efficace(element_ennemi)):
            return 2.0
        elif (self.est_peu_efficace(element_ennemi)):
            return 0.5
        else:
            return 1.0

