class Combat:
    def __init__(self, joueur, ennemi):
        self.joueur = joueur
        self.ennemi = ennemi
        self.tour = 1

    def est_fini(self) -> bool:
        return self.joueur.pv <= 0 or self.ennemi.pv <= 0

    def etat(self) -> str:
        return (
            f"\n=== TOUR {self.tour} ===\n"
            f"{self.joueur.nom} -> PV: {self.joueur.pv} (total {self.joueur.get_pv()})\n"
            f"{self.ennemi.nom} -> PV: {self.ennemi.pv} (total {self.ennemi.get_pv()})\n"
        )

    def attaque(self, attaquant, defenseur) -> str:
        # On exécute l'attaque, et on gère le cas où attaquer() ne retourne rien
        res = attaquant.attaquer(defenseur)
        degats = res if res is not None else "?"
        return f"{attaquant.nom} attaque {defenseur.nom} -> dégâts: {degats} | PV {defenseur.nom}: {defenseur.pv}"

    def run(self):
        """Boucle interactive : c'est toi qui choisis les actions."""
        print("🎮 Combat démarré !")
        print("Tape 1 pour attaquer, 2 pour passer, q pour quitter.")

        while not self.est_fini():
            print(self.etat())

            # --- Tour joueur ---
            choix = input("Ton action (1=attaquer, 2=passer, q=quitter) : ").strip().lower()

            if choix == "q":
                print("👋 Tu as quitté le combat.")
                return

            if choix == "1":
                print(self.attaque(self.joueur, self.ennemi))
            elif choix == "2":
                print(f"{self.joueur.nom} passe son tour.")
            else:
                print("❌ Choix invalide, réessaie.")
                continue  # on ne consomme pas le tour si c'est invalide

            if self.est_fini():
                break

            # --- Tour ennemi (au choix : manuel aussi) ---
            choix_ennemi = input("Action ennemi (1=attaquer, 2=passer) : ").strip().lower()
            if choix_ennemi == "1":
                print(self.attaque(self.ennemi, self.joueur))
            else:
                print(f"{self.ennemi.nom} passe son tour.")

            self.tour += 1

        # Fin
        print(self.etat())
        if self.joueur.pv <= 0:
            print("💀 Tu as perdu… mais t’inquiète, revanche direct !")
        else:
            print("🏆 Tu as gagné ! Allah y3tik sa7a 😄")
