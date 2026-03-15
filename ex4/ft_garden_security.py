class SecurePlant:
    """
    Represents a plant with protected height and age to ensure data integrity.
    """

    def __init__(self, name: str, height: int, age: int):
        """Initialize a SecurePlant instance with validation."""
        self.name = name
        self.__height = 0
        self.__age = 0
        self.set_height(height)
        self.set_age(age)

    def set_height(self, height: int):
        """Set plant height if non-negative; print error otherwise."""
        if height >= 0:
            self.__height = height
            print(f"Height updated: {height}cm [OK]")
        else:
            print(f"Invalid operation attempted: height {height}cm [REJECTED]")
            print("Security: Negative height rejected")
            return

    def set_age(self, age: int):
        """Set plant age if non-negative; print error otherwise."""
        if age >= 0:
            self.__age = age
            print(f"Age updated: {age} days [OK]\n")
        else:
            print(f"Invalid operation attempted: age {age} days [REJECTED]")
            print("Security: Negative age rejected")
            return

    def get_height(self):
        """Return the plant's current height."""
        return self.__height

    def get_age(self):
        """Return the plant's current age."""
        return self.__age

    def print_infos(self):
        """
        Print the plant's information in a formatted way.
        """
        print(f"Plant created: {self.name}")
        self.get_height()
        self.get_age()
        print(f"\nCurrent plant: {self.name} ({self.__height}cm, {self.__age} days)")


if __name__ == "__main__":
    print("=== Garden Security System ===")
    flower = SecurePlant("Rose", 25, 30)
    flower.set_height(-5)
    flower.print_infos()
