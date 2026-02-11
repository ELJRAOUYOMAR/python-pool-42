#!/usr/bin/env python3 

"""
secure system that pretects and encapsulates sensitive data.
"""


class SecurePlant:
    # __height = 0
    # __age = 0

    def __init__(self, name: str) -> None:
        """
        initiate a new PlantSecure
        
        Args:
            name(str): name of the plant
        """
        self.name = name
        print(f'Plant created: {self.name}')

    def get_height(self) -> int:
        """
        getter of height
        """
        return self.__height
    
    def set_height(self, height: int) -> None:
        """
        setter of height
        """
        if height >= 0:
            self.__height = height
            print(f'Height updated: {self.__height}cm [OK]')
        else: 
            print(f'\nInvalid operation attempted: height {height}cm [REJECTED]')
            print("Security: Negative height rejected")

    def get_age(self) -> int:
        """
        getter of age
        """
        return self.__age
    
    def set_age(self, age: int) -> None:
        """
        getter of age
        """
        if age >= 0:
            self.__age = age
            print(f'Age updated: {self.__age} days [OK]')
        else:
            print(f'Invalid operation attempted: height {age}cm [REJECTED]')
            print("Security: Negative height rejected")
    

plant = SecurePlant("Rose")
# set valid values
plant.set_height(25)
plant.set_age(30)
# set invalid values
plant.set_height(-5)

print(f'\nCurrent plant: {plant.name} ({plant.get_height()}cm, {plant.get_age()} days)')