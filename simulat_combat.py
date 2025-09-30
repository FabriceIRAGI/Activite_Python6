import random

class Personnage:
    def __init__(self, nom, points_de_vie, force):
        """
        Initialise un personnage avec un nom, des points de vie et une force d'attaque.

        :param nom: str - Le nom du personnage.
        :param points_de_vie: int - Les points de vie du personnage.
        :param force: int - La force d'attaque du personnage.
        """
        self.nom = nom
        self.points_de_vie = points_de_vie
        self.force = force
    
    def est_vivant(self):
        """
        Vérifie si le personnage est encore en vie.

        :return: bool - True si le personnage a des points de vie, sinon False.
        """
        return self.points_de_vie > 0
    
    def attaquer(self, autre):
        """
        Attaque un autre personnage, infligeant des dégâts aléatoires basés sur la force.

        :param autre: Personnage - Le personnage cible de l'attaque.
        """
        degats = random.randint(0, self.force)  # Dégâts aléatoires entre 0 et la force du personnage
        autre.points_de_vie -= degats  # Réduit les points de vie de l'autre personnage
        print(f"{self.nom} attaque {autre.nom} et inflige {degats} points de dégâts.")
    
    def afficher_etat(self):
        """
        Affiche l'état actuel du personnage (nom et points de vie).
        """
        print(f"{self.nom} - Points de vie: {self.points_de_vie}")

def simulateur_combat(personnage1, personnage2):
    """
    Simule un combat entre deux personnages jusqu'à ce que l'un d'eux soit vaincu.

    :param personnage1: Personnage - Le premier personnage participant au combat.
    :param personnage2: Personnage - Le deuxième personnage participant au combat.
    """
    print("Le combat commence !")
    while personnage1.est_vivant() and personnage2.est_vivant():
        personnage1.attaquer(personnage2)  # Personnage 1 attaque Personnage 2
        personnage2.afficher_etat()  # Affiche l'état de Personnage 2
        
        if not personnage2.est_vivant():  # Vérifie si Personnage 2 est vaincu
            print(f"{personnage2.nom} a été vaincu ! {personnage1.nom} gagne le combat !")
            break
        
        personnage2.attaquer(personnage1)  # Personnage 2 attaque Personnage 1
        personnage1.afficher_etat()  # Affiche l'état de Personnage 1
        
        if not personnage1.est_vivant():  # Vérifie si Personnage 1 est vaincu
            print(f"{personnage1.nom} a été vaincu ! {personnage2.nom} gagne le combat !")

# Exemple d'utilisation
hero = Personnage("Héros", 100, 20)  # Création d'un héros avec 100 PV et 20 de force
monstre = Personnage("Monstre", 80, 25)  # Création d'un monstre avec 80 PV et 25 de force

simulateur_combat(hero, monstre)  # Lancement du simulateur de combat
