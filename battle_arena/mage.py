from battle_arena.character import Character


class Mage(Character):
    def __init__(self,name,health,attack_power,defense):
        super().__init__(name,health,attack_power,defense)

    def attack(self, other_ch):
        super().attack(other_ch)
        self.attack_power *= 1.5


