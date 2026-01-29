#!/usr/bin/env python3

"""
three types of plants and every type has its characterestic
"""


class Plant:
    """
    new instance of plant

    Args:
    name(str): name of the plant
    height(int): height of the plant
    age(int): age of the plant
    """
    def __init__(self, name: str, height: int, age: int) -> None:
        self._name = name
        self._height = height
        self._age = age
        print(f'{self._name} ({self.__class__.__name__}:'
              '{self._height}cm, {self._age} days)',
              end="")


class Flower(Plant):
    """
    new instance of flower

    Args:
    color(str): color of the flower
    """
    def __init__(self, name, height, age, color: str) -> None:
        super().__init__(name, height, age)
        self.color = color
        print(f'{self.color} color')

    def bloom(self) -> None:
        """
        just print a simple msg of flower blooming
        """
        print(f'{self._name} is blooming beautifully!\n')


class Tree(Plant):
    """
    new instance of Tree

    Args:
    trunk_diameter(int): diameter of the tree
    """
    def __init__(self, name, height, age, trunk_diameter: int) -> None:
        super().__init__(name, height, age)
        self.trunk_diameter = trunk_diameter
        print(f'{self.trunk_diameter}cm diameter')

    def produce_shade(self) -> None:
        """
        print a simple msg includes the diameter of the tree
        """
        print(f'{self._name} provides {self.trunk_diameter}'
              'square meters of shade\n')


class Vegetable(Plant):
    """
    new instance of Vegetable

    Args:
    harvest_season(str): harvest season the the vegetable
    nutritional_value(str): nutritional_value of the vegetable
    """
    def __init__(self, name, height, age, harvest_season: str,
                 nutritional_value: str) -> None:
        super().__init__(name, height, age)
        self.harvest_season = harvest_season
        self.nutritional_value = nutritional_value
        print(f'{self.harvest_season} harvest')

    def get_nutritional_value(self):
        """
        print a simple msg to represent the nutritional value
        """
        print(f'{self._name} is rich in {self.nutritional_value}')


print("=== Garden Plant Types ===\n")

flower = Flower("Rose", 25, 30, "red")
flower.bloom()

tree = Tree("Dak", 500, 1825, 50)
tree.produce_shade()

vegetable = Vegetable("Tomato", 80, 90, "summer", "vitamin C")
vegetable.get_nutritional_value()
