from abc import ABC, abstractmethod

from character_fabric.character import Warrior, Magician, Archer

class CharacterCreator(ABC):
    """
    Abstract class for a character creator
    """
    def __init__(self, name, level):
        self.name = name
        self.level = level

    @abstractmethod
    def factory_method(self):
        pass

    def view_stats(self):
        character = self.factory_method()
        return character.show_stats()

class WarriorCreator(CharacterCreator):
    """
    Creator class for a warrior
    """
    def factory_method(self):
        return Warrior("warrior", self.name, self.level)

class ArcherCreator(CharacterCreator):
    """
    Creator class for a archer
    """
    def factory_method(self):
        return Archer("archer", self.name, self.level)

class MagicianCreator(CharacterCreator):
    """
    Creator class for a magician
    """
    def factory_method(self):
        return Magician("magician", self.name, self.level)