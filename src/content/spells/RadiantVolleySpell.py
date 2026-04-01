from Level import *
from .RadianceBuff import RadianceBuff

class RadiantVolleySpell(Spell):

    def on_init(self):
        self.name = "Radiant Volley"
        self.range = 10
        self.tags = [Tags.Holy, Tags.Sorcery]
        self.level = 1
        self.max_charges = 25
        self.damage = 1
        self.num_bolts = 9
        self.stats.append('num_bolts')

    def get_description(self):
        return ("Fires [{num_bolts}:num_summons] bolts of radiant energy at an enemy.\n"
                "Each bolt deals [{damage}_holy:holy] damage and applies 1 stack of [Radiance].\n"
                "If a unit's current HP is less than or equal to its [Radiance] stacks, it immediately dies.").format(**self.fmt_dict())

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

        for _ in range(self.get_stat('num_bolts')):
            if not target.is_alive():
                break
            
            # Show bolt
            self.caster.level.show_beam(Point(self.caster.x, self.caster.y), Point(target.x, target.y), Tags.Holy)
            
            # Deal damage
            self.caster.level.deal_damage(target.x, target.y, self.get_stat('damage'), Tags.Holy, self)
            
            if target.is_alive():
                # Apply Radiance stack
                buff = target.get_buff(RadianceBuff)
                if not buff:
                    buff = RadianceBuff()
                    target.apply_buff(buff)
                
                buff.stacks += 1
                
                # Check execution
                if target.cur_hp <= buff.stacks:
                    target.kill()
                    break
            
            yield
