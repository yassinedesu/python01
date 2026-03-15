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
            age (int): age in days.
        """
        self.name = name
        self.height = height
        self.days = age

    def grow(self):
        """
        Simulate the plant growing by increasing its height by 1 cm.
        """
        self.height += 1

    def age(self):
        """
        Simulate the plant aging by increasing its age by 1 day.
        """
        self.days += 1

    def get_info(self):
        """
        Print the plant's information in a formatted way.
        """
        print(f"{self.name}: {self.height}cm, {self.days} days old")


rose = Plant("Rose", 25, 30)
progress = rose.height
print("=== Day 1 ===")
rose.get_info()
for i in range(6):
    rose.grow()
    rose.age()
print("=== Day 7 ===")
current = rose.height
rose.get_info()
print(f"Growth this week: +{current - progress}cm")
