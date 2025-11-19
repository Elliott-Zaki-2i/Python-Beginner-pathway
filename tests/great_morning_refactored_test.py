import unittest
from unittest.mock import patch
import sys
import os


sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from src.great_morning_refactored import search_key_bowl, search_back_pocket, unlock_front_door, user_choice

class TestGameFunctions(unittest.TestCase):

    def test_search_key_bowl(self):
        content = search_key_bowl()
        self.assertIn("You flipped the key bowl upside down and emptied its contents.", content)

    def test_search_back_pocket_adds_key(self):
        key_ring = []
        content = search_back_pocket(key_ring)
        self.assertIn("Hurray, to you're absolute relief, you've found the key to the front door!", content)
        self.assertIn("Front_Door_Key", key_ring)

    def test_unlock_front_door_success(self):
        key_ring = ["Front_Door_Key"]
        front_door_key, content = unlock_front_door(key_ring)
        self.assertTrue(front_door_key)
        self.assertIn("Congratulations!! You've unlocked the front door and you're finally on your way to work!", content)

    def test_unlock_front_door_fail(self):
        key_ring = []
        front_door_key, content = unlock_front_door(key_ring)
        self.assertFalse(front_door_key)
        self.assertIn("The door remains locked. It appears you've still not located the key", content)



if __name__ == '__main__':
    unittest.main()