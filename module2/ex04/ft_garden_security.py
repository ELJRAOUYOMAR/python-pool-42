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

    def get_height(self) -> int:
        """
        getter of height
        """
        return self.__height
    
    def set_height(self, height) -> None:
        """
        setter of height
        """
        self.__height = height

    def get_age(self) -> int:
        """
        getter of age
        """
        return self.__age
    
    def set_age(self, age) -> None:
        """
        getter of age
        """
        self.__age = age

    def __str__(self):
        """
        diplay infos of the security plant
        """
        if self.__height <  0 or self.__age < 0:
            print(f"Invalid operation attempted: {'height' if self.__height < 0 else 'age' } {self.__height} [REJECTED]")
            print(f'Security: Negative {'height' if self.__height < 0 else 'age' } rejected')
            return
        print(f'Plant created: {self.name}')
        print(f'Height updated: {self.__height}cm [OK]')
        print(f'Age updated: {self.__age}days [OK]')

    def display_current_data(self):
        return f'current plant: {self.name} ({self.__height}cm, {self.__age} days)'


    
