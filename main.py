"""
Module defining the Garden class.

Provides functionality for managing a garden simulation, including
adding and displaying plants and pests, harvesting produce, and
saving and loading garden data.
"""

import json
from datetime import datetime
from vegetable import Vegetable
from fruittree import Fruittree
from pest import Pest


class Garden:
    """Class for representing a garden with different plants and pests.
    
    The Garden class allows the user to:
    - Add vegetables.
    - Add fruit trees.
    - Add pests.
    - Display plants and pests.
    - Harvest vegetables and fruit.
    - Save and load garden data.
    
    Attributes
    ----------
    garden_list: list
        A nested list containing plants, fruits and pests data.
      
    """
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
    def __repr__(self):
        self.garden_list[0].sort(key=lambda plant: plant[0])
        return (
            '\n'
            '#### Plants in the garden ####\n'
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
    def load_garden(self):
        """
        Loads the saved garden data into garden_list.
        
        Returns
        -------
        None
        """
        with open("garden.json", "r", encoding="utf-8") as file:
            self.garden_list = json.load(file)
    def show_garden(self):
        """
        Shows the garden content.
        
        Returns
        -------
        garden_list: list
            A nested list containing plants, fruits and pests data.
        
        """
        print(self)
    def add_vegetable(self):
        """
        Adds a vegetable to the garden_list.
        
        Parameters
        ----------
        vegetable: Vegetable
            A Vegetable object
            
        Returns
        -------
        None
        """
        vegetable = str(input("Enter the name of the vegetable: "))
        veg = Vegetable(vegetable)
        self.garden_list[0].append([veg.name, veg.yieldsize, veg.tree])
    def add_fruit_tree(self):
        """
        Adds a fruit tree to the garden_list.
        
        Parameters
        ----------
        fruit_tree: Fruittree
        A Fruittree object
            
        Returns
        -------
        None
        """
        fruit_tree = str(input("Enter the name of the fruit: "))
        fruit = Fruittree(fruit_tree)
        self.garden_list[0].append([fruit.name, fruit.yieldsize, fruit.tree])
    def harvest(self):
        """
        Returns the garden content, all plants excluding the ones affected by pest, and sets 
        the vegetables content to zero.
        
        Returns
        --------
        garden_list items: str
        """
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
              if plant[2] is False
              else f"Harvested {plant[1]} kgs of fruit from the {plant[0]} tree"
              for plant in fresh_plant_list
            )
        )
        self.garden_list = [
            [plant for plant in fresh_plant_list if plant[2]], []
        ]
    def pest_in_garden_list(self, pesttype):
        """
        Decides whether certain plants are affected by certain pest types.

        Parameters
        ----------
        pesttype : str
            The type of pest to search for in the garden_list
            
        Returns
        -------
        bool
            True if the specified pest type is found in the garden_list, False if not
        """
        if len(self.garden_list[1]) == 0:
            return False
        if any(pesttype == pest[0] for pest in self.garden_list[1]):
            return True
        return False
    def add_pest(self):
        """
        Adds a pest type to the garden_list
        
        Parameters
        ----------
        pesttype: str
        
        Returns
        -------
        None
        """
        end = False
        while not end:
            pest_input = input(self.PEST_INPUT_PROMPT).lower()
            match pest_input:
                case 'a':
                    pest = Pest(0)
                    if self.pest_in_garden_list(pest.pesttype[0]) is False:
                        self.garden_list[1].append(pest.pesttype)
                    end=True
                case 'c':
                    pest = Pest(1)
                    if self.pest_in_garden_list(pest.pesttype[0]) is False:
                        self.garden_list[1].append(pest.pesttype)
                    end=True
                case 'f':
                    pest = Pest(2)
                    if self.pest_in_garden_list(pest.pesttype[0]) is False:
                        self.garden_list[1].append(pest.pesttype)
                    end=True
                case 's':
                    pest = Pest(3)
                    if self.pest_in_garden_list(pest.pesttype[0]) is False:
                        self.garden_list[1].append(pest.pesttype)
                    end=True
                case _:
                    print(f"Unknown input: {pest_input}. Please try again.")
    def clear_garden(self):
        """
        Clears the garden_list from all plants and pests
        
        Returns
        -------
        empty garden_list: list
        """
        self.garden_list = [[], []]
    def save_garden(self):
        """
        Saves the garden_list with its content to a JSON file
        
        Returns
        -------
        JSON file
        """
        with open("garden.json", "w", encoding="utf-8") as file:
            json.dump(self.garden_list, file, indent =4)
    def main_loop(self):
        """
        Loads the garden_list content from JSON file and presents different options to the user
        
        Parameters
        ----------
        s: Display plants and pests
        v: Add vegetables
        f: Add fruit trees
        h: Harvest vegetables and fruit
        p: Add pests
        x: Clear garden_list from its content
        q: Save garden data and exit application
        """
        self.load_garden()
        end = False
        while not end:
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
                    end = True
                case _:
                    print(f"Unknown input: {user_input}. Please try again.")
    def main():
        """
        Creates a Garden object and starts the main application loop
        
        Returns
        -------
        None
        """
def main():
    """
    Starts the Garden application.

    Creates a Garden instance and starts the main application
    loop, allowing the user to manage the garden.
    """
    garden = Garden()
    garden.main_loop()
if __name__ == "__main__":
    main()
