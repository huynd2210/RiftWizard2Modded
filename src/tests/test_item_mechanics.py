import sys
import os
import unittest

# Add relevant package paths for testing
_cur_dir = os.path.dirname(os.path.abspath(__file__))
_src_dir = os.path.dirname(_cur_dir)
for _sub in ['engine', 'content', 'ui']:
    _path = os.path.join(_src_dir, _sub)
    if _path not in sys.path:
        sys.path.append(_path)

from Game import Game
from Level import Level, Point, Tags
from Unit import Unit
from Item import Item
from Consumables import heal_potion, teleporter

class TestItemMechanics(unittest.TestCase):

    def setUp(self):
        self.level = Level(15, 15)
        self.unit = Unit()
        self.unit.max_hp = 100
        self.unit.cur_hp = 50
        self.unit.name = "TestUnit"
        self.unit.stationary = True
        self.unit.spells = [] # Remove any default spells
        self.level.add_obj(self.unit, 5, 5)

    def test_given_empty_inventory_when_items_added_then_quantity_increases(self):
        # Given: An empty inventory
        potion = heal_potion()
        
        # When: A potion is added
        self.unit.add_item(potion)
        
        # Then: The inventory contains one potion with quantity 1
        self.assertEqual(len(self.unit.items), 1)
        self.assertEqual(self.unit.items[0].name, "Healing Potion")
        self.assertEqual(self.unit.items[0].quantity, 1)
        
        # When: Another potion of the same type is added
        potion2 = heal_potion()
        self.unit.add_item(potion2)
        
        # Then: The inventory still contains one entry with quantity 2
        self.assertEqual(len(self.unit.items), 1)
        self.assertEqual(self.unit.items[0].quantity, 2)

    def test_given_damaged_unit_with_potion_when_potion_used_then_unit_healed(self):
        # Given: A unit with 50/100 HP and a healing potion
        potion = heal_potion()
        self.unit.add_item(potion)
        self.assertEqual(self.unit.cur_hp, 50)
        
        # When: The unit uses the healing potion
        spell = self.unit.items[0].spell
        self.level.act_cast(self.unit, spell, 5, 5)
        self.level.advance(full_turn=True)
        
        # Then: The unit's HP is restored to 100
        self.assertEqual(self.unit.cur_hp, 100)
        
        # And: The potion is removed from the inventory
        self.assertEqual(len(self.unit.items), 0)

    def test_given_multiple_potions_when_one_used_then_quantity_decreases(self):
        # Given: A unit with two healing potions
        self.unit.add_item(heal_potion())
        self.unit.add_item(heal_potion())
        self.assertEqual(self.unit.items[0].quantity, 2)
        
        # When: One potion is used
        spell = self.unit.items[0].spell
        self.level.act_cast(self.unit, spell, 5, 5)
        self.level.advance(full_turn=True)
        
        # Then: One potion remains in the inventory
        self.assertEqual(len(self.unit.items), 1)
        self.assertEqual(self.unit.items[0].quantity, 1)

    def test_given_unit_with_teleporter_when_teleported_then_unit_location_updates(self):
        # Given: A unit at (5, 5) with a teleporter item
        tp = teleporter()
        self.unit.add_item(tp)
        self.assertEqual(self.unit.x, 5)
        
        # When: The unit uses the teleporter to move to (10, 10)
        spell = self.unit.items[0].spell
        self.level.act_cast(self.unit, spell, 10, 10)
        self.level.advance(full_turn=True)
        
        # Then: The unit is relocated to (10, 10)
        self.assertEqual(self.unit.x, 10)
        self.assertEqual(self.unit.y, 10)
        
        # And: The teleporter is consumed
        self.assertEqual(len(self.unit.items), 0)

if __name__ == "__main__":
    unittest.main()
