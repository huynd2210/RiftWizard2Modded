from Level import *
from CommonContent import *
import random
from Variants import *
from Monsters import *
import BossSpawns
import Spells
import sys
import os
from Upgrade import Equipment

# Items per chest.  3?  4?  5?
CHEST_SIZE = 3

SLOT_NAMES = {
	ITEM_SLOT_AMULET: "Amulet",
	ITEM_SLOT_STAFF: "Staff",
	ITEM_SLOT_HEAD: "Helmet",
	ITEM_SLOT_ROBE: "Robe",
	ITEM_SLOT_BOOTS: "Boots",
}

# Tag, Name, Weight
ring_tags = [
	(Tags.Fire, "Fiery", 1),
	(Tags.Ice, "Icy", 1),
	(Tags.Lightning, "Electric", 1),
	(Tags.Nature, "Living", 1),
	(Tags.Dark, "Sinister", 1),
	(Tags.Holy, "Golden", 1),
	(Tags.Arcane, "Mystic", 1),
	(Tags.Sorcery, "Sorcerous", 1),
	(Tags.Enchantment, "Enchanting", 1),
	(Tags.Conjuration, "Conjured", 1)
]

ring_tag_weights = [r[2] for r in ring_tags]

# Stat, 
ring_stats = [
	("damage", "dagger", 3, 1.5),
	("damage", "orb", 0.25, 1.2),
	("max_charges", "tome", 1, .75),
	("range", "lens", 1, 1),
	("num_summons", "flag", 1, .5),
	("radius", "disk", 1, .5),
	("minion_health", "scale", .25, .5),
	("minion_damage", "claw", .25, .5),
	("minion_damage", "fang", 3, .5),
	("duration", "hourglass", .25, .75),
	("minion_duration", "horn", 4, .25)
]

ring_stat_weights = [r[3] for r in ring_stats]

hat_tag_names = [
	(Tags.Fire, "flame"),
	(Tags.Physical, "force"),
	(Tags.Lightning, "spark"),
	(Tags.Dark, "dark"),
	(Tags.Poison, "toxin"),
	(Tags.Ice, "ice"),
	(Tags.Holy, "gold"),
	(Tags.Arcane, "star"),
]
