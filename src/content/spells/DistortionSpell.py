from Level import *
from .DistortionBuff import DistortionBuff, DistortionMarkProp
from .ChromaticSigilBuff import ChromaticSigilBuff
import random

import logging
spell_logger = logging.getLogger("Spells")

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
        if attr == 'quick_cast':
            if getattr(self, 'quick_cast_flag', False):
                return True
            if self.caster and self.caster.get_buff(DistortionBuff):
                return True
        return Spell.get_stat(self, attr, base)

    def can_cast(self, x, y):
        if self.caster and self.caster.get_buff(DistortionBuff):
            self.quick_cast_flag = True
            return True
        res = Spell.can_cast(self, x, y) and self.caster.level.can_move(self.caster, x, y, teleport=True)
        if res:
            self.quick_cast_flag = False
        return res

    def get_impacted_tiles(self, x, y):
        if self.caster and self.caster.get_buff(DistortionBuff):
            return [Point(x, y)]
        return self.caster.level.get_points_in_ball(x, y, self.get_stat('radius'), diag=True)

    def cast(self, x, y):
        buff = self.caster.get_buff(DistortionBuff)
        if buff:
            # Recast - Return to mark
            self.quick_cast_flag = True
            spell_logger.debug("Distortion Recast: Attempting return to (%d, %d). Current quick_cast_used: %s" % (buff.return_x, buff.return_y, str(self.caster.quick_cast_used)))
            self.caster.level.show_effect(self.caster.x, self.caster.y, Tags.Arcane)
            
            # Find a valid point to return to (in case the original is blocked)
            dest = self.caster.level.get_summon_point(buff.return_x, buff.return_y)
            if dest:
                spell_logger.debug("Distortion Recast: Returning to (%d, %d)" % (dest.x, dest.y))
                self.caster.level.act_move(self.caster, dest.x, dest.y, teleport=True)
                self.caster.level.show_effect(dest.x, dest.y, Tags.Arcane)
            else:
                spell_logger.warning("Distortion Recast: No valid return point found near (%d, %d)" % (buff.return_x, buff.return_y))
                
            self.caster.remove_buff(buff)
            # Reset quick_cast_used to allow further actions this turn
            self.caster.quick_cast_used = False
            spell_logger.debug("Distortion Recast: Completed. quick_cast_used reset to False.")
        else:
            self.quick_cast_flag = False
            # First cast
            old_x, old_y = self.caster.x, self.caster.y
            spell_logger.debug("Distortion First Cast: Dashing from (%d, %d) to (%d, %d)" % (old_x, old_y, x, y))
            
            # Move to target
            self.caster.level.act_move(self.caster, x, y, teleport=True)
            
            # Burst damage at destination (Chebyshev / square AOE)
            targets = self.caster.level.get_units_in_ball(Point(self.caster.x, self.caster.y), self.get_stat('radius'), diag=True)
            for u in targets:
                if are_hostile(self.caster, u):
                    sigil = u.get_buff(ChromaticSigilBuff)
                    self.caster.level.deal_damage(u.x, u.y, self.get_stat('damage'), Tags.Arcane, self)
                    # Detonate sigil if it's still there (e.g. was a different element) or if we want forced detonation
                    if sigil and u.is_alive() and sigil.applied:
                        spell_logger.debug("Distortion First Cast: Detonating Chromatic Sigil on %s" % u.name)
                        sigil.detonate()
            
            # Place mark prop and buff
            prop = DistortionMarkProp(self.caster)
            self.caster.level.add_prop(prop, old_x, old_y)
            self.caster.apply_buff(DistortionBuff(old_x, old_y, prop), self.get_stat('duration'))
            spell_logger.debug("Distortion First Cast: Mark placed at (%d, %d)" % (old_x, old_y))
            
        yield
