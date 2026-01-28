#!/usr/bin/env python3

"""
simulate plant growth over time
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

    
    def get_info(self):
        """
        display informations of a specific plant
        """
        return f'{self.name}: {self.height}cm, {self.age} days old'

    def grow(self, size: int)->None:
        """
        grow the plant
        
        Args:
        size(int): size we need to grow with
        """
        self.height = self.height + size

    def grow_age(self, days: int)->None:
        """
        add a specific age to the original age
        
        Args:
        days(int): age we need to add
        """
        self.age += days
        return self.get_info(), f'Growth this weel: +{days}cm'


plant = Plant("Rose", 25, 30)

print("=== Day 1 ===")
print(plant.get_info())

print("=== Day 7 ===")
plant.grow(6)
print(plant.grow_age(6)[0])
print(plant.grow_age(6)[1])