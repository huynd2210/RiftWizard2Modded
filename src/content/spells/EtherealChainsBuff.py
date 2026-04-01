from Level import *
from Buff import Stun

class EtherealChainsBuff(Buff):
    def __init__(self, spell):
        Buff.__init__(self)
        self.spell = spell
        self.caster = spell.caster
        self.name = "Ethereal Chains"
        self.buff_type = BUFF_TYPE_CURSE
        self.stack_type = STACK_REPLACE
        self.color = Tags.Lightning.color
        self.asset = ['status', 'soulbound'] # Fits Ethereal Chains theme

    def on_init(self):
        self.description = "A spectral tether binds this unit to the caster. If the tether is not broken by losing line of sight within 2 turns, the unit will be stunned and damaged."

    def on_advance(self):
        # Check LOS to caster
        if not self.owner.level.can_see(self.owner.x, self.owner.y, self.caster.x, self.caster.y):
            self.owner.level.combat_log.debug("The tether of %s was broken!" % self.owner.name)
            self.owner.remove_buff(self)
            return

        # Visual tether effect - yellow line
        self.owner.level.show_beam(Point(self.caster.x, self.caster.y), Point(self.owner.x, self.owner.y), Tags.Lightning)

    def on_unapplied(self):
        # If duration expired (turns_left == 0) and unit still alive
        if self.turns_left == 0 and self.owner.is_alive():
            self.owner.level.combat_log.debug("The Ethereal Chains of %s have fully bound!" % self.owner.name)
            self.owner.deal_damage(20, Tags.Arcane, self.spell)
            if self.owner.is_alive():
                self.owner.apply_buff(Stun(), 5)
