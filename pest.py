class Pest:
  def __init__(self, type):
    self.pesttype = [
      ['Aphids', 50, ['onion', 'tomato', 'apple']],
      ['Caterpillars', 51, ['carrot', 'orange', 'lemon']],
      ['Fruitflies', 50, ['pepper', 'tomato', 'apple', 'orange']],
      ['Spidermites', 51, ['onion', 'cucumber', 'lemon', 'oliv']]
    ][type]
    