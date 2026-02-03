from combatant import Combattant

class Ennemi(Combattant):
    def __init__(self, nom: str, pv: int, attaque: int, defense: int, taille: float, dangerosite: int = 1):
        super().__init__(nom, pv, attaque, defense, taille)
        self.dangerosite = dangerosite

    def agir(self, cible):
        return self.attaquer(cible)
