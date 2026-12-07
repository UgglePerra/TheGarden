from plant import Plant
import random

class Vegetable(Plant):
  def __init__(self, name, tree=False):
    super().__init__(name)
    self.tree = tree
    self.yieldsize = random.randint(1,5)