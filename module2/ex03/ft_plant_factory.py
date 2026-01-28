#!/usr/bin/env python3
"""
Garden Plant management system
a program to track and display plant infos.
"""


class Plant:
    total_plants = 0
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
        Plant.total_plants += 1

    def __str__(self):
        """
        returns the human-readable string representation of of the object
        """
        return f'created: {self.name} ({self.height}cm, {self.age} days)'


plant1 = Plant("Rose", 25, 30)
plant2 = Plant("Oak", 200, 365)
plant3 = Plant("Cactus", 5, 90)
plant4 = Plant("Sunflower", 80, 45)
plant5 = Plant("Fern", 15, 120)

plants = [plant1, plant2, plant3, plant4, plant5]

for plant in plants:
    print(plant)

print(f'\nTotal plants created: {Plant.total_plants}')