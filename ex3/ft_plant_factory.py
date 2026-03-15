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

    def print_infos(self):
        """
        Print the plant's information in a formatted way.
        """
        print(f"Created: {self.name} ({self.height}cm, {self.age} days)")


rose = Plant("Rose", 25, 30)
oak = Plant("Oak", 200, 365)
cactus = Plant("Cactus", 5, 90)
sunflower = Plant("Sunflower", 80, 45)
fern = Plant("Fern", 15, 120)
print("=== Plant Factory Output ===")
rose.print_infos()
oak.print_infos()
cactus.print_infos()
sunflower.print_infos()
fern.print_infos()
print("\nTotal plants created: 5")
