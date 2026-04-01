from Level import *
from Monsters import Unit
from Buff import Buff
from Event import EventOnDeath
import Consumables
import Spells
import Monsters
import Equipment

class ArenaRegenBuff(Buff):
    def __init__(self):
        Buff.__init__(self)
        self.name = "Arena Regen"
        self.buff_type = BUFF_TYPE_PASSIVE
        self.counter = 0

    def on_advance(self):
        self.counter += 1
        if self.counter >= 10:
            self.owner.cur_hp = self.owner.max_hp
            self.counter = 0
            self.owner.level.show_effect(self.owner.x, self.owner.y, Tags.Heal)

class ArenaDummyHighHP(Unit):
    def __init__(self):
        Unit.__init__(self)
        self.name = "High HP Dummy"
        self.max_hp = 10000
        self.cur_hp = 10000
        self.team = TEAM_ENEMY
        self.stationary = True
        self.asset = ['char', 'golem']
        self.spells.append(Spells.SimpleMeleeAttack(0))
        self.apply_buff(ArenaRegenBuff())

class ArenaRespawnBuff(Buff):
    def __init__(self, x, y):
        Buff.__init__(self)
        self.name = "Arena Respawn Tracker"
        self.buff_type = BUFF_TYPE_PASSIVE
        self.spawn_x = x
        self.spawn_y = y

    def on_advance(self):
        # Respawn after 1 turn
        new_dummy = ArenaDummyRespawn()
        self.owner.level.add_obj(new_dummy, self.spawn_x, self.spawn_y)
        # Remove the spawner unit
        self.owner.level.remove_obj(self.owner)
        self.owner.remove_buff(self)

class ArenaDeathHandlerBuff(Buff):
    def __init__(self):
        Buff.__init__(self)
        self.name = "Arena Death Handler"
        self.buff_type = BUFF_TYPE_PASSIVE

    def on_init(self):
        self.owner_triggers[EventOnDeath] = self.on_death

    def on_death(self, evt):
        # Create an invisible "spawner" unit to handle the delay
        # Spawn at a nearby point to avoid the tile we are currently occupying (since remove_obj hasn't finished yet)
        p = self.owner.level.get_summon_point(self.owner.x, self.owner.y, radius_limit=1, diag=True)
        if not p:
            # Fallback to a larger area if (rarely) blocked
            p = self.owner.level.get_summon_point(self.owner.x, self.owner.y, radius_limit=3, diag=True)
        
        if not p:
            return

        spawner = Unit()
        spawner.name = "Spawner"
        spawner.max_hp = 1
        spawner.cur_hp = 1
        spawner.team = TEAM_PLAYER
        spawner.asset = ['UI', 'friendly_bg']
        self.owner.level.add_obj(spawner, p.x, p.y)
        spawner.apply_buff(ArenaRespawnBuff(self.owner.x, self.owner.y))

class ArenaDummyRespawn(Unit):
    def __init__(self):
        Unit.__init__(self)
        self.name = "Respawning Dummy"
        self.max_hp = 50
        self.cur_hp = 50
        self.team = TEAM_ENEMY
        self.stationary = True
        self.asset = ['char', 'skeletal']
        self.spells.append(Spells.SimpleMeleeAttack(0))
        self.apply_buff(ArenaDeathHandlerBuff())

class ArenaChest(Prop):
    def __init__(self):
        # Prop has no __init__
        self.name = "Arena Chest"
        self.description = "Contains every item in the game. Does not despawn."
        self.asset = ['tiles', 'shrine', 'shrine_white']

    def on_player_enter(self, player):
        # Grant all equipment
        import Equipment
        # Collect all equipment constructors
        all_equip = []
        for name in dir(Equipment):
            attr = getattr(Equipment, name)
            if callable(attr) and not name.startswith("__") and name not in ['get_forced_equip', 'Upgrade', 'Equipment', 'SpellUpgrade']:
                try:
                    item = attr()
                    if isinstance(item, Equipment.Equipment):
                        player.add_item(item)
                except:
                    continue

        # Grant all consumables
        for cons_fn, weight in Consumables.all_consumables:
            player.add_item(cons_fn())
        
        player.level.combat_log.debug("The Arena Chest bestows everything upon you!")
        # Do NOT remove self
