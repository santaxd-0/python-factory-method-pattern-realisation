from abc import ABC, abstractmethod

class Character(ABC):
    """
    Abstract class for a character
    """
    __hp: int
    __base_attack: int
    __base_defence: int

    def __init__(self, character_type, name, level):
        self.character_type = character_type
        self.name = name
        self.level = level

    @abstractmethod
    def attack(self):
        """
        Method to calculate character attack based on base_attack
        and character level
        """
        pass

    @abstractmethod
    def defence(self):
        """
        Method to calculate character defence based on base_attack
        and character level
        """
        pass

    def show_stats(self):
        """
        Method to show a stats of created Character
        """
        return (f"\n"
              f"------Character info-------\n"
              f"\n"
              f"Character type: {self.character_type}\n"
              f"Character class: {type(self).__name__}\n"
              f"Character name: {self.name}\n"
              f"Character level: {self.level}\n"
              f"Character attack: {self.attack()}\n"
              f"Character defence: {self.defence()}")

class Warrior(Character):
    """
    Implementation of warrior class
    """
    __hp = 8
    __base_attack = 4
    __base_defence = 10

    def attack(self):
        return self.__base_attack * self.level + 1

    def defence(self):
        return self.__base_defence * self.level + 1

class Archer(Character):
    """
    Implementation of archer class
    """
    __hp = 5
    __base_attack = 8
    __base_defence = 4

    def attack(self):
        return self.__base_attack * self.level + 3

    def defence(self):
        return self.__base_defence * self.level + 3

class Magician(Character):
    """
    Implementation of Magician class
    """
    __hp = 4
    __base_attack = 10
    __base_defence = 6

    def attack(self):
        return self.__base_attack * self.level + 2

    def defence(self):
        return self.__base_defence * self.level + 2