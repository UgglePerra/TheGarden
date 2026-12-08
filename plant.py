"""
Module defining the Plant superclass.

Provides the base class for different plant types, storing
each plant's name and its initial pest infection status.
"""

class Plant:
    """
    Superclass representing a plant in the garden.
    
    Stores the plant's name and sets initial information about pest infection.
    """
    def __init__(self, name, pest_infected= False):
        self.name = name
        self.pest_infected = pest_infected
        