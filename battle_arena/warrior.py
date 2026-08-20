from battle_arena.character import Character


class Warrior(Character):
    def __init__(self,name,health,attack_power,defense):
        super().__init__(name,health,attack_power,defense)

    def attack(self,other_ch):

        super().attack(other_ch)
        self.attack_power += 5

