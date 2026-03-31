from Level import *
from .BladeDanceBuff import BladeDanceBuff
from .ChromaticSigilBuff import ChromaticSigilBuff
from Buff import Stun
import logging

spell_logger = logging.getLogger("Spells")

class BladeDanceSpell(Spell):

    def on_init(self):
        self.name = "Blade Dance"
        self.tags = [Tags.Physical, Tags.Sorcery]
        self.level = 1
        self.max_charges = 10
        self.range = 5
        self.base_damage = 10
        self.stack_damage = 5
        self.cooldown_on_failure = 3
        
        self.stats.append('base_damage')
        self.stats.append('stack_damage')
        self.stats.append('cooldown_on_failure')
        
        self.quick_cast_flag = False

    def get_description(self):
        buff = self.caster.get_buff(BladeDanceBuff) if self.caster else None
        stacks = buff.stacks if buff else 0
        current_damage = self.get_stat('base_damage') + self.get_stat('stack_damage') * stacks
        
        desc = ("Dashes behind a nearby enemy, dealing [{base_damage} + {stack_damage} per Blade Dance stack:physical] damage.\n"
                "If the target is stunned, consumes the stun to deal damage multiplied by the remaining duration.\n"
                "If the target dies or was stunned, your turn does not end.\n"
                "If the target survives, this spell is put on a [{cooldown_on_failure}_turn:cooldown] cooldown.\n"
                "Each cast grants 1 Blade Dance stack.\n\n"
                "Current Stacks: [ {stacks} :max_charges]\n"
                "Current Damage: [ {current_damage} :physical]").format(
                    stacks=stacks, 
                    current_damage=current_damage, 
                    **self.fmt_dict())
        return desc

    def can_cast(self, x, y):
        if not Spell.can_cast(self, x, y):
            return False
        
        # Manhattan distance check
        dist = abs(self.caster.x - x) + abs(self.caster.y - y)
        if dist > self.get_stat('range'):
            return False
            
        # Must target an enemy
        target = self.caster.level.get_unit_at(x, y)
        if not target or not are_hostile(self.caster, target):
            return False
            
        # Cannot dash to enemy over chasm
        if self.caster.level.tiles[x][y].is_chasm:
            return False

        # Set quick_cast flag for the engine's turn-ending check
        # We check if it's already stunned or if our damage is likely to kill it
        buff = self.caster.get_buff(BladeDanceBuff)
        stacks = buff.stacks if buff else 0
        damage = self.get_stat('base_damage') + self.get_stat('stack_damage') * stacks
        
        stun_buff = target.get_buff(Stun)
        if stun_buff:
            # Stunned damage multiplier
            damage *= stun_buff.turns_left
            
        # If target is stunned or damage is lethal, don't end turn
        if stun_buff or target.cur_hp <= damage:
            self.quick_cast_flag = True
        else:
            self.quick_cast_flag = False
            
        return True

    def cast(self, x, y):
        target = self.caster.level.get_unit_at(x, y)
        if not target:
            yield
            return

        self.quick_cast_flag = False
        
        # Get stacks
        buff = self.caster.get_buff(BladeDanceBuff)
        if not buff:
            buff = BladeDanceBuff()
            self.caster.apply_buff(buff, 1000) # Large duration, reset by Unit.refresh()
        
        stacks = buff.stacks
        damage = self.get_stat('base_damage') + self.get_stat('stack_damage') * stacks
        
        # Dash behind logic
        dx = x - self.caster.x
        dy = y - self.caster.y
        bx = x + (1 if dx > 0 else -1 if dx < 0 else 0)
        by = y + (1 if dy > 0 else -1 if dy < 0 else 0)
        
        dest = Point(bx, by)
        if not self.caster.level.can_move(self.caster, bx, by, teleport=True):
            # Try other adjacent spots if the "perfect" behind is blocked
            adj = self.caster.level.get_adjacent_points(Point(x, y))
            adj = [p for p in adj if self.caster.level.can_move(self.caster, p.x, p.y, teleport=True)]
            if adj:
                # Pick the one furthest from original position (Manhattan)
                dest = max(adj, key=lambda p: distance(p, Point(self.caster.x, self.caster.y), diag=False, euclidean=False))
            else:
                dest = None

        if dest:
            self.caster.level.show_effect(self.caster.x, self.caster.y, Tags.Physical)
            self.caster.level.act_move(self.caster, dest.x, dest.y, teleport=True)
            self.caster.level.show_effect(dest.x, dest.y, Tags.Physical)

        # Stun logic
        stun_buff = target.get_buff(Stun)
        target_was_stunned = stun_buff is not None
        if target_was_stunned:
            duration = stun_buff.turns_left
            target.remove_buff(stun_buff)
            damage = (self.get_stat('base_damage') + self.get_stat('stack_damage') * stacks) * duration
            self.quick_cast_flag = True

        # Deal damage
        self.caster.level.deal_damage(x, y, damage, Tags.Physical, self)
        
        # Check death
        if not target.is_alive() or target_was_stunned:
            self.quick_cast_flag = True
            # Reset quick_cast_used to allow chaining as long as the condition is met
            self.caster.quick_cast_used = False
        else:
            # Cooldown on failure
            self.caster.cool_downs[self] = self.get_stat('cooldown_on_failure')

        # Increment stacks
        buff.stacks += 1
        
        yield

    def get_stat(self, attr, base=None):
        if attr == 'quick_cast':
            return getattr(self, 'quick_cast_flag', False)
        return Spell.get_stat(self, attr, base)
