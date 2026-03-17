class Plant:
    """
    A class to represent a plant in the garden.

    Attributes:
        name (str): The name of the plant.
        height (int): The height of the plant in centimeters.
        age (int): The age of the plant in days.
    """

    def __init__(self, name: str, height: int, age: int):
        """
        Initialize a new Plant instance.

        Args:
            name (str): Name of the plant.
            height (int): Height in centimeters.
            age (int): Age in days.
        """
        self.name = name
        self.height = height
        self.age = age


class Flower(Plant):
    """Represents a flower with a color attribute and blooming behavior."""

    def __init__(self, name: str, height: int, age: int, color: str):
        """Initialize a Flower instance."""
        super().__init__(name, height, age)
        self.color = color

    def bloom(self):
        print(f"{self.name} is blooming beautifully!\n")


class Tree(Plant):
    def __init__(self, name: str, height: int, age: int, trunk_diameter: int):
        super().__init__(name, height, age)
        self.trunk_diameter = trunk_diameter

    def produce_shade(self):
        print(f"{self.name} provides", end=" ")
        print(f"{self.trunk_diameter} square meters of shade\n")


class Vegetable(Plant):
    def __init__(
        self,
        name: str,
        height: int,
        age: int,
        harvest_season: str,
        nutritional_value: str,
    ):
        super().__init__(name, height, age)
        self.harvest_season = harvest_season
        self.nutritional_value = nutritional_value


rose = Flower("Rose", 25, 30, "red")
jasmine = Flower("jasmine", 15, 23, "white")
oak = Tree("Oak", 500, 1825, 50)
coconut = Tree("coconut", 520, 1890, 57)
tomato = Vegetable("Tomato", 80, 90, "summer", "vitamin C")
potato = Vegetable("Potato", 12, 36, "summer", "vitamin C")


print("=== Garden Plant Types ===\n")

print(f"{rose.name} (Flower): {rose.height}cm,", end=" ")
print(f"{rose.age} days, {rose.color} color")
rose.bloom()
print(f"{jasmine.name} (Flower): {jasmine.height}cm,", end=" ")
print(f"{jasmine.age} days, {jasmine.color} color")
jasmine.bloom()

print(f"{oak.name} (Tree): {oak.height}cm,", end=" ")
print(f"{oak.age} days, {oak.trunk_diameter}cm diameter")
oak.produce_shade()
print(f"{coconut.name} (Tree): {coconut.height}cm,", end=" ")
print(f"{coconut.age} days, {coconut.trunk_diameter}cm diameter")
coconut.produce_shade()

print(f"{tomato.name} (Vegetable): {tomato.height}cm,", end=" ")
print(f"{tomato.age} days, {tomato.harvest_season} harvest")
print(f"{tomato.name} is rich in {tomato.nutritional_value}\n")
print(f"{potato.name} (Vegetable): {potato.height}cm,", end=" ")
print(f"{potato.age} days, {potato.harvest_season} harvest")
print(f"{potato.name} is rich in {potato.nutritional_value}")
