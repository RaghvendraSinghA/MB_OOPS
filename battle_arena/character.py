class Character():
    def __init__(self,name,health,attack_power,defense):
        self.name = name
        self.health = health
        self.defense = defense
        self.attack_power = attack_power
        self.default_attack_power = 8



    def attack(self,other_ch):
        damage = abs(self.attack_power - other_ch.defense)

        other_ch.attack_power -= self.default_attack_power
        self.attack_power += self.default_attack_power

        other_ch.take_damage(damage)

    def take_damage(self,damage):
        self.health -= damage

        return self.is_alive()

    def is_alive(self):

        if self.health > 0:
            return True
        else:
            return False

    def __str__(self):
        return (f"Player is {self.name} with health = {self.health} ,attack power = {self.attack_power} and defense "
                f"= {self.defense}.")

