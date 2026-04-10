from abc import ABC, abstractmethod


class Creature(ABC):
    name: str
    type_of_cr: str

    @abstractmethod
    def attack(self) -> str:
        pass

    def describe(self) -> str:
        return f"{self.name} is a {self.type_of_cr} type Creature"


class Flameling(Creature):
    def __init__(self) -> None:
        self.name = "Flameling"
        self.type_of_cr = "Fire"

    def attack(self) -> str:
        return "Flameling uses Ember!"


class Pyrodon(Creature):
    def __init__(self) -> None:
        self.name = "Pyrodon"
        self.type_of_cr = "Fire/Flying"

    def attack(self) -> str:
        return "Pyrodon uses Flamethrower!"


class Torragon(Creature):
    def __init__(self) -> None:
        self.name = "Torragon"
        self.type_of_cr = "Water"

    def attack(self) -> str:
        return "Torragon uses Hydro Pump!"


class Aquabub(Creature):
    def __init__(self) -> None:
        self.name = "Aquabub"
        self.type_of_cr = "Water"

    def attack(self) -> str:
        return "Aquabub uses Water Gun!"
