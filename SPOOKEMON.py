from Spookemon.ATTAQUE import Attaque
from Spookemon.TYPE import Type


class Spookemon :
    def __init__(self, nom, type, pvMax, defence, attaques):
        self.nom = nom
        self.type = type
        self.pvMax = pvMax
        self.pv = pvMax
        self.defence = defence
        self.attaques: list[Attaque] = attaques
        self.vaincu = False

    def subir_degats(self, degats):
        self.pv -= degats
        print(f"{self.nom} a subit {degats} dégât(s)")
        if self.pv <=0:
            self.pv = 0
            self.vaincu = True

    def attaque(self, spooke_cible : "Spookemon", num_attaque):
        atk_utilisee = self.attaques[num_attaque]
        type_attaque : Type = atk_utilisee.type

        coefficient_multiplicateur = type_attaque.multiplicateur(spooke_cible.type)

        degats_bruts = atk_utilisee.puissance
        degats_fiscaux = (degats_bruts * coefficient_multiplicateur) - (spooke_cible.defence/5)
        degats_fiscaux = max(1, degats_fiscaux)

        if coefficient_multiplicateur > 1 : message = "C'est efficace"
        elif coefficient_multiplicateur < 1 : message = "C'est peu efficace"
        else : message = "L'attaque a réussie mais sans plus ni moins"

        print(message)
        spooke_cible.subir_degats(degats_fiscaux)

    def __repr__(self):
        return f"{self.nom}, avec {self.pvMax} PV MAX et {self.defence} défence"

