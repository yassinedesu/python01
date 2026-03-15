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
        print(f"{self.name}: {self.height}cm, {self.age} days old")


rose = Plant("Rose", 25, 30)
sunflower = Plant("Sunflower", 80, 45)
cactus = Plant("Cactus", 15, 120)
print("=== Garden Plant Registry ===")
rose.print_infos()
sunflower.print_infos()
cactus.print_infos()
