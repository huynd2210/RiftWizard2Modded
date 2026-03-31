from Level import *
from Event import EventOnDamaged, EventOnDeath

class ChromaticSigilBuff(Buff):
    def __init__(self, spell, sigil_element):
        self.spell = spell
        self.sigil_element = sigil_element
        Buff.__init__(self)

    def on_init(self):
        self.name = "Chromatic Sigil (%s)" % self.sigil_element.name
        self.buff_type = BUFF_TYPE_CURSE
        self.stack_type = STACK_REPLACE
        self.color = self.sigil_element.color
        self.asset = ['status', 'burning']
        self.owner_triggers[EventOnDamaged] = self.on_damaged
        self.owner_triggers[EventOnDeath] = self.on_death
        self.trigger_damage = 18

    def on_damaged(self, evt):
        if evt.source == self:
            return
            
        damage_types = evt.damage_type if isinstance(evt.damage_type, list) else [evt.damage_type]
        if self.sigil_element in damage_types:
            self.owner.deal_damage(self.trigger_damage, self.sigil_element, self)
            if self.owner.is_alive():
                self.owner.remove_buff(self)

    def on_death(self, evt):
        if self.spell and self.spell.cur_charges < self.spell.get_stat('max_charges'):
            self.spell.cur_charges += 1

    def detonate(self):
        self.owner.deal_damage(self.trigger_damage, self.sigil_element, self)
        if self.owner.is_alive():
            self.owner.remove_buff(self)
