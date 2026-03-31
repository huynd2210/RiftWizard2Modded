from Level import *
from .DistortionBuff import DistortionBuff, DistortionMarkProp
from .ChromaticSigilBuff import ChromaticSigilBuff
import random

class DistortionSpell(Spell):

    def on_init(self):
        self.name = "Distortion"
        self.tags = [Tags.Arcane, Tags.Sorcery]
        self.level = 1
        self.damage = 15
        self.max_charges = 5
        self.range = 6
        self.duration = 4
        self.radius = 1
        self.can_target_self = True

    def get_description(self):
        return ("Dashes to target, dealing [{damage}_arcane:arcane] damage to enemies in a [{radius}_radius:radius] around the destination.\n"
                "Leaves a distortion mark at your original location for [{duration}_turns:duration].\n"
                "While the mark is active, you can recast this spell for [0_charges:max_charges] from anywhere to return to the mark.\n"
                "This spell detonates any [Chromatic Sigil] on enemies hit.").format(**self.fmt_dict())

    def can_pay_costs(self):
        if self.caster and self.caster.get_buff(DistortionBuff):
            return True
        return Spell.can_pay_costs(self)

    def pay_costs(self):
        if self.caster and self.caster.get_buff(DistortionBuff):
            return
        Spell.pay_costs(self)

    def get_stat(self, attr, base=None):
        if attr == 'range' and self.caster and self.caster.get_buff(DistortionBuff):
            return RANGE_GLOBAL
        return Spell.get_stat(self, attr, base)

    def can_cast(self, x, y):
        if self.caster and self.caster.get_buff(DistortionBuff):
            return True
        return Spell.can_cast(self, x, y) and self.caster.level.can_move(self.caster, x, y, teleport=True)

    def cast(self, x, y):
        buff = self.caster.get_buff(DistortionBuff)
        if buff:
            # Recast - Return to mark
            self.caster.level.show_effect(self.caster.x, self.caster.y, Tags.Arcane)
            self.caster.level.act_move(self.caster, buff.return_x, buff.return_y, teleport=True)
            self.caster.level.show_effect(buff.return_x, buff.return_y, Tags.Arcane)
            self.caster.remove_buff(buff)
        else:
            # First cast
            old_x, old_y = self.caster.x, self.caster.y
            
            # Move to target
            self.caster.level.act_move(self.caster, x, y, teleport=True)
            
            # Burst damage at destination
            targets = self.caster.level.get_units_in_ball(Point(self.caster.x, self.caster.y), self.get_stat('radius'))
            for u in targets:
                if are_hostile(self.caster, u):
                    sigil = u.get_buff(ChromaticSigilBuff)
                    self.caster.level.deal_damage(u.x, u.y, self.get_stat('damage'), Tags.Arcane, self)
                    # Detonate sigil if it's still there (e.g. was a different element) or if we want forced detonation
                    if sigil and u.is_alive() and sigil.applied:
                        sigil.detonate()
            
            # Place mark prop and buff
            prop = DistortionMarkProp(self.caster)
            self.caster.level.add_obj(prop, old_x, old_y)
            self.caster.apply_buff(DistortionBuff(old_x, old_y, prop), self.get_stat('duration'))
            
        yield
