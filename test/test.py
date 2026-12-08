import unittest
from unittest.mock import patch
import json
from main import Garden
from vegetable import Vegetable
from fruittree import Fruittree
from pest import Pest


class TestGarden(unittest.TestCase):
  
  def setUp(self):
    self.garden = Garden()
    self.garden.load_garden()
    
  @patch("builtins.input", return_value="carrot")
  def test_add_vegetable(self, mock_input):
    self.garden.add_vegetable()
    self.assertIn('carrot', [plant[0] for plant in self.garden.garden_list[0]])
    
  @patch("builtins.input", return_value="apple")
  def test_add_fruit_tree(self, mock_input):
    self.garden.add_fruit_tree()
    self.assertIn('apple', [plant[0] for plant in self.garden.garden_list[0]])
    
  def test_clear_garden(self):
    self.garden.clear_garden()
    self.assertEqual([[], []], self.garden.garden_list)
  
