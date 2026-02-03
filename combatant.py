class Combattant:
    def __init__(self, nom: str, pv: int, attaque: int, defense: int, taille: float):
        self.nom = nom
        self.pv = pv
        self.attaque = attaque
        self.defense = defense
        self.taille = taille
        self.arme = None
        self.armure = None

    def get_pv(self) -> int:
        bonus = self.armure.pv if self.armure is not None else 0
        return self.pv + bonus

    def attaquer(self, cible) -> float:
        bonus_arme = self.arme.degat if self.arme is not None else 0
        degats = self.attaque + bonus_arme
        return cible.get_hurt(degats)

    def get_hurt(self, montant):
        degats_reels = max(0, montant - self.defense)
        self.pv -= degats_reels
        if self.pv < 0:
            self.pv = 0
        return degats_reels
