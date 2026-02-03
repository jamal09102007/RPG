from combatant import Combattant

class Perso(Combattant):
    def __init__(self, nom: str, pv: int, attaque: int, defense: int, taille: float, niveau: int = 1):
        super().__init__(nom, pv, attaque, defense, taille)
        self.niveau = niveau
        self.xp = 0
