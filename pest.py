"""
Module defining the Pest class.

Provides a class for representing different pest types, including
their names, the plant species they affect, and the week of the
year in which affected plants are destroyed.
"""

class Pest:
    """
    Class for representing a list of pest types, which 
    plant types it affects and at which time of year (week number)
    
    Attributes
    ----------
    pesttype: list
        A list containing information about the selected pest type:
        - Pest name (str)
        - Week number (int): when affected plants are destroyed
        - list[str]: a list of plants affected by this pest type
        
    Parameters
    ----------
    idx: int
        The index used to select a pest type from the list
    """
    def __init__(self, idx):
        self.pesttype = [
          ['Aphids', 50, ['onion', 'tomato', 'apple']],
          ['Caterpillars', 51, ['carrot', 'orange', 'lemon']],
          ['Fruitflies', 50, ['pepper', 'tomato', 'apple', 'orange']],
          ['Spidermites', 51, ['onion', 'cucumber', 'lemon', 'oliv']]
        ][idx]
      