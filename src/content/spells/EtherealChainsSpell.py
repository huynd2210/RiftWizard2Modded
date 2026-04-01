from Level import *
from .EtherealChainsBuff import EtherealChainsBuff

class EtherealChainsSpell(Spell):

    def on_init(self):
        self.name = "Ethereal Chains"
        self.range = 3
        self.tags = [Tags.Arcane, Tags.Enchantment]
        self.max_charges = 10
        self.level = 1
        self.damage = 10
        self.bind_duration = 2
        
        self.stats.append('bind_duration')

    def get_description(self):
        return ("Binds an enemy with spectral chains, dealing [{damage}_arcane:arcane] damage.\n"
                "If the target does not break line of sight within [{bind_duration}_turns:duration], "
                "the chains fully bind, dealing [20_arcane:arcane] damage and applying [stun:stun] for [5_turns:duration].").format(**self.fmt_dict())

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

        # Visual tether effect on cast
        self.caster.level.show_beam(Point(self.caster.x, self.caster.y), Point(x, y), Tags.Lightning)

        # Deal initial damage
        self.caster.level.deal_damage(x, y, self.get_stat('damage'), Tags.Arcane, self)
        
        # If target survives, apply tether
        if target.is_alive():
            target.apply_buff(EtherealChainsBuff(self), self.get_stat('bind_duration'))
            
        yield
