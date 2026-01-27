#!/usr/bin/env python3
"""
Garden Plant management system
a program to track and display plant infos.
"""


class Plant:
    """
    a blueprint class representing a plant in the garden

    attributes:
        name(str): name of the plant
        height(int):the height of the plant in centimeters
        age(int): the age of the plant in days
    """

    def __init__(self, name: str, height: int, age: int):
        """
        initilize a new plant instance

        Args:
        name(str): name of the plant
        height(int): height in cm
        age(int): age in days
        """
        self.name = name
        self.height = height
        self.age = age

    def __str__(self):
        """
        returns the human-readable string representation of of the object
        """
        return f'{self.name}: {self.height}cm, {self.age} days old'


palnt1 = Plant("Rose", 25, 30)
palnt2 = Plant("Sunflower", 80, 45)
palnt3 = Plant("Cactus", 15, 120)

plants = [palnt1, palnt2, palnt3]

for plant in plants:
    print(plant)
