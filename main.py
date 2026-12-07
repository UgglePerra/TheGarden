import json
from datetime import datetime
from vegetable import Vegetable
from fruittree import Fruittree
from pest import Pest


class Garden:
  INPUT_PROMPT = (
    "\n"
    "Choose an option: \n"
    "\t s - Show all plants and pests\n"
    "\t v - Add vegetable\n"
    "\t f - Add fruit tree\n"
    "\t h - Harvest\n"
    "\t p - Add pest\n"
    "\t x - Clear garden list\n"
    "\t q - Quit\n"
    "\n\t > "
  )
  
  PEST_INPUT_PROMPT = (
    "\n"
    "Choose an option: \n"
    "\t a - Aphids\n"
    "\t c - Caterpillars\n"
    "\t f - Fruitflies\n"
    "\t s - Spidermites\n"
    "\n\t > "
  )
  
  def __init__(self):
    self.garden_list = [[], []]
    
  def load_garden(self):
    with open("garden.json", "r", encoding="utf-8") as file:
      self.garden_list = json.load(file)
    
  def __repr__(self):
    #self.garden_list[0].sort()
    self.garden_list[0].sort(key=lambda plant: plant[0])
    return (
      '\n'
      '#### Plants in the garden ####\n'
      #+ '\n'.join(self.garden_list[0])
      + '\n'.join(
              f"{plant[0]:<10}\tYieldsize:{plant[1]} kgs"
              for plant in self.garden_list[0]
            )
    
      + '\n\n#### Pests in the garden  ####\n'
      + '\n'.join(
        f"{pest[0]:<10}\tWeek:{pest[1]}"
        for pest in self.garden_list[1]
      )
    )
  
  def show_garden(self):
    print(self)
    
  def add_vegetable(self):
    vegetable = str(input("Enter the name of the vegetable: "))
    veg = Vegetable(vegetable)
    self.garden_list[0].append([veg.name, veg.yieldsize, veg.tree])
      
  def add_fruit_tree(self):
    fruit_tree = str(input("Enter the name of the fruit: "))
    fruit = Fruittree(fruit_tree)
    self.garden_list[0].append([fruit.name, fruit.yieldsize, fruit.tree])
        
  def harvest(self):
    plant_dict = {}
    for name, amount, tree in self.garden_list[0]:
      if name in plant_dict:
        plant_dict[name][0] += amount
      else:
        plant_dict[name] = [amount,tree]
    plant_list =[ [name, amount, tree] for name, (amount, tree) in plant_dict.items()]
    week_now = datetime.now().isocalendar().week
    current_pest_list = list(dict.fromkeys(
      plant 
      for pest in self.garden_list[1]
      if pest[1] == week_now
      for plant in pest[2]
    ))
    fresh_plant_list = [
      plant for plant in plant_list
      if plant[0] not in current_pest_list
    ]
    print(
      '#### Harvest              ####\n'
      + '\n'.join(
        f"Harvested {plant[1]} kgs of {plant[0]}"
        if plant[2] == False
        else f"Harvested {plant[1]} kgs of fruit from the {plant[0]} tree"
        for plant in fresh_plant_list
      )
    )
    self.garden_list = [
      [plant for plant in fresh_plant_list if plant[2]], []
    ]
  
  def pest_in_garden_list(self, pesttype):
    if len(self.garden_list[1]) == 0:
      return False
    elif any(pesttype == pest[0] for pest in self.garden_list[1]):
      return True
    else: 
      return False
      
  
  def add_pest(self):
    quit = False
    while not quit:
      pest_input = input(self.PEST_INPUT_PROMPT).lower()
      match pest_input:
        case 'a':
          pest = Pest(0)
          if self.pest_in_garden_list(pest.pesttype[0]) == False:
            self.garden_list[1].append(pest.pesttype)
          quit=True
        case 'c':
          pest = Pest(1)
          if self.pest_in_garden_list(pest.pesttype[0]) == False:
            self.garden_list[1].append(pest.pesttype)
          quit=True
        case 'f':
          pest = Pest(2)
          if self.pest_in_garden_list(pest.pesttype[0]) == False:
            self.garden_list[1].append(pest.pesttype)
          quit=True
        case 's':
          pest = Pest(3)
          if self.pest_in_garden_list(pest.pesttype[0]) == False:
            self.garden_list[1].append(pest.pesttype)
          quit=True
        case _:
          print(f"Unknown input: {pest_input}. Please try again.")
          
  def clear_garden(self):
    self.garden_list = [[], []]
    
  def save_garden(self):
    with open("garden.json", "w", encoding="utf-8") as file:
      json.dump(self.garden_list, file, indent =4)
  
  def main_loop(self):
    self.load_garden()
    quit = False
    while not quit:
      user_input = input(self.INPUT_PROMPT).lower()
      match user_input:
        case 's':
          self.show_garden()
        case 'v':
          self.add_vegetable()
        case 'f':
          self.add_fruit_tree()
        case 'h':
          self.harvest()
        case 'p':
          self.add_pest()
        case 'x':
          self.clear_garden()
        case 'q':
          self.save_garden()
          quit = True
        case _:
          print(f"Unknown input: {user_input}. Please try again.")
          
      
garden = Garden()
garden.main_loop()
