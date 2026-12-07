from plant import Plant
import random


class Fruittree(Plant):
  def __init__(self, name, tree = True):
    super().__init__(name)
    self.tree = tree
    self.yieldsize = random.randint(5,20)
    
    
    
