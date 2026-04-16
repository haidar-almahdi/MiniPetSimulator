class Pet:
    def __init__(self, name, energy_level):
        self.name = name
        self.energy_level = energy_level

    def feed_pet(self):
        self.energy_level += 10
        print(f"{self.name} is fed! Energy +10")

    def play_with_pet(self):
        self.energy_level -= 5
        print(f"{self.name} played! Energy -5")
