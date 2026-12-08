"""
Module defining the Fruittree subclass.

Provides a class representing fruit trees, inheriting common
plant attributes from the Plant superclass and assigning each
fruit tree a randomly generated yield size between 5 and 20.
"""

import random
from plant import Plant


class Fruittree(Plant):
    """
    Class representing a fruit tree.

    Inherits the name attribute from Plant and adds attributes
    describing whether the plant is a tree and its randomly
    generated yield size (5-20).
    """
    def __init__(self, name, tree = True):
        super().__init__(name)
        self.tree = tree
        self.yieldsize = random.randint(5,20)
      