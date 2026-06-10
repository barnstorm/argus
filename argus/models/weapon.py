from argus.models.item import *
from random import randint

class Weapon(Item):

    def __init__(self,name, description, value, attack):
        self.name = name
        self.description = description
        self.value = value
        self.attack = attack
        self.damage = None
        self._max = 0
        self._uuid = str(uuid1())

    def _damage(self):
        """
        Calculate the damage dealt by this weapon.

        Rolls a random value between 1 and the weapon's attack rating
        (inclusive). Subclasses may override this method to implement
        weapon-specific damage formulas.

        :return: the rolled damage value
        """
        self.damage = randint(1, max(1, self.attack))
        return self.damage
