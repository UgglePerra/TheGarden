""""
Module containing unit tests for the Garden application.

Uses unittests to test garden functionality, including adding vegetables, adding fruit trees, 
and clearing the garden. Mocking is used to simulate user input.
"""

import unittest
from unittest.mock import patch
from main import Garden


class TestGarden(unittest.TestCase):
    """
    Test class for the Garden application.

    Contains unit tests for the Garden class methods, verifying that plants can be added and 
    that the garden contents can be cleared.
    """
    def setUp(self):
        """
        Sets up the test environment before each test.

        Creates a Garden object and loads the garden data.
        """
        self.garden = Garden()
        self.garden.load_garden()
    @patch("builtins.input", return_value="carrot")
    def test_add_vegetable(self, mock_input):
        """Tests adding a vegetable to the garden.

        Simulates user input and verifies that the vegetable
        is correctly added to the garden list.
        """
        self.garden.add_vegetable()
        self.assertIn('carrot', [plant[0] for plant in self.garden.garden_list[0]])
    @patch("builtins.input", return_value="apple")
    def test_add_fruit_tree(self, mock_input):
        """Tests adding a fruit tree to the garden.
        
        Simulates user input and verifies that the fruit tree
        is correctly added to the garden list.
        """
        self.garden.add_fruit_tree()
        self.assertIn('apple', [plant[0] for plant in self.garden.garden_list[0]])
    def test_clear_garden(self):
        """
        Tests clearing the garden.

        Verifies that clearing the garden removes all plants
        and pests from the garden list.
        """
        self.garden.clear_garden()
        self.assertEqual([[], []], self.garden.garden_list)
        