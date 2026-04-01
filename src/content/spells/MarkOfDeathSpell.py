from Level import *
from .MarkOfDeathBuff import MarkOfDeathBuff

class MarkOfDeathSpell(Spell):

    def on_init(self):
        self.name = "Mark of Death"
        self.range = 5
        self.tags = [Tags.Dark, Tags.Enchantment]
        self.max_charges = 1
        self.level = 1
        self.duration = 5

    def get_description(self):
        return ("Marks an enemy for death for [{duration}_turns:duration].\n"
                "All damage taken by the target during this time is stored.\n"
                "When the mark expires, the target takes [40%:physical] of the stored damage as physical damage.").format(**self.fmt_dict())

    def can_cast(self, x, y):
        if not Spell.can_cast(self, x, y):
            return False
        
        target = self.caster.level.get_unit_at(x, y)
        if not target or not are_hostile(self.caster, target):
            return False
            
        return True

    def cast(self, x, y):
        target = self.caster.level.get_unit_at(x, y)
        if not target:
            return

        target.apply_buff(MarkOfDeathBuff(self), self.get_stat('duration'))
        yield
