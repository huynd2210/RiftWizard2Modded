from Level import *
from Event import EventOnDamaged

class MarkOfDeathBuff(Buff):
    def __init__(self, spell):
        Buff.__init__(self)
        self.spell = spell
        self.name = "Mark of Death"
        self.buff_type = BUFF_TYPE_CURSE
        self.stack_type = STACK_REPLACE
        self.color = Tags.Dark.color
        self.asset = ['status', 'sealed_fate']
        self.stored_damage = 0
        self.owner_triggers[EventOnDamaged] = self.on_damaged

    def on_init(self):
        self.description = "Stores all damage taken. When this mark expires, the unit takes 40% of the stored damage as physical damage."

    def on_damaged(self, evt):
        # Don't store damage from the final trigger to avoid infinite loops (though unapply shouldn't trigger this)
        if evt.source == self:
            return
        
        self.stored_damage += evt.damage

    def on_unapplied(self):
        if self.stored_damage > 0 and self.owner.is_alive():
            final_damage = int(self.stored_damage * 0.4)
            if final_damage > 0:
                self.owner.level.combat_log.debug("%s's Mark of Death triggers for %d damage!" % (self.owner.name, final_damage))
                self.owner.deal_damage(final_damage, Tags.Physical, self)

    def get_tooltip(self):
        return "Stored Damage: %d" % self.stored_damage
