from mon_perso import Perso
from ennemie import Ennemi
from arme import Arme
from armure import Armure
from combat import Combat

def main():
    jamal = Perso("Jamal", 200, 60, 50, 170.0, niveau=3)
    bandit = Ennemi("Bandit", 140, 35, 10, 180.0, dangerosite=2)

    jamal.arme = Arme(15)
    jamal.armure = Armure(30, "cuir")

    combat = Combat(jamal, bandit)
    combat.run()

if __name__ == "__main__":
    main()