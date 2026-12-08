"""
Module defining the Vegetable subclass.

Provides a class representing vegetables, inheriting common
plant attributes from the Plant superclass and assigning each
vegetable a randomly generated yield size between 1 and 5.
"""

import random
from plant import Plant


class Vegetable(Plant):
    """
    Class representing a vegetable.
    
    Inherits the name attribute from Plant and adds attributes
    describing whether the vegetable grows on a tree and its
    randomly generated yield size (1-5).
    """
    def __init__(self, name, tree=False):
        super().__init__(name)
        self.tree = tree
        self.yieldsize = random.randint(1,5)
        