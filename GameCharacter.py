class GameCharacter:
    def __init__(self, name, health):
        self.name = name
        self.health = health

    def take_damage(self, damage):
        if damage > 0:
            self.health = self.health - damage

    def heal(self, amount):
        for i in range(amount):
            self.health = self.health + 1
