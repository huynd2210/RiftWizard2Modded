from Level import *
from .ChromaticSigilBuff import ChromaticSigilBuff
import random

class ChromaticSigilSpell(Spell):

    def on_init(self):
        self.name = "Chromatic Sigil"
        self.tags = [Tags.Arcane, Tags.Enchantment]
        self.level = 1
        self.damage = 9
        self.max_charges = 10
        self.range = 7
        self.duration = 3
        
        self.upgrades = {}
        
    def get_description(self):
        return ("Deals [{damage}_arcane:arcane] damage to an enemy and marks them with a random elemental sigil for [{duration}_turns:duration].\n"
                "If the target takes damage of the same element as the sigil, they take an additional 18 damage of that element and the sigil is consumed.\n"
                "If the targeted enemy is killed by this spell or while having the sigil, regain a charge.").format(**self.fmt_dict())
                
    def cast(self, x, y):
        target = self.owner.level.get_unit_at(x, y)
        if not target:
            return
            
        elements = [Tags.Physical, Tags.Fire, Tags.Lightning, Tags.Dark, Tags.Poison, Tags.Holy, Tags.Arcane, Tags.Ice]
        sigil_element = random.choice(elements)
        
        # Check for existing sigil to avoid double refund if the initial damage kills
        had_sigil = any(isinstance(b, ChromaticSigilBuff) for b in target.buffs)

        # Deal initial damage
        self.owner.level.deal_damage(x, y, self.get_stat('damage'), Tags.Arcane, self)
        
        # Check if target is killed by the initial damage
        if not target.is_alive():
            # If it didn't have a sigil, we must refund here.
            # If it HAD a sigil, the sigil's on_death will have already handled the refund.
            if not had_sigil:
                if self.cur_charges < self.get_stat('max_charges'):
                    self.cur_charges += 1
        else:
            # Remove any existing sigils (replacement rule)
            for b in list(target.buffs):
                if isinstance(b, ChromaticSigilBuff):
                    target.remove_buff(b)

            # Apply the sigil
            buff = ChromaticSigilBuff(self, sigil_element)
            target.apply_buff(buff, self.get_stat('duration'))
            
        yield
