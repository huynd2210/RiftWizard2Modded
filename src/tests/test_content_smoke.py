import sys
import os
import random

# Add relevant package paths for testing
_cur_dir = os.path.dirname(os.path.abspath(__file__))
_src_dir = os.path.dirname(_cur_dir)
for _sub in ['engine', 'content', 'ui']:
    _path = os.path.join(_src_dir, _sub)
    if _path not in sys.path:
        sys.path.append(_path)

from Game import *
from Level import *
from Spells import *
from LevelGen import LevelGenerator
from Mutators import *

def setup_test_board(level):
    # Checker the board with high hp low damage enemies with each tag
    for tile in level.iter_tiles():
        if tile.x == tile.y == 0 or tile.unit:
            continue

        # Leave empty space from indices 5 to 8
        if tile.x > 5 or tile.y > 5:
            continue

        if ((tile.x + tile.y) % 2 == 0):
            unit = Unit()
            unit.cur_hp = 39
            unit.max_hp = 40
            unit.tags = list(monster_tags)
            team_idx = ((tile.x + tile.y) % 4) // 2
            unit.team = [TEAM_PLAYER, TEAM_ENEMY][team_idx]

            # Always physical for now- make varied?
            unit.spells.append(SimpleMeleeAttack(1))
            level.add_obj(unit, tile.x, tile.y)

def get_test_target(level, player, spell):
    if spell.can_target_self:
        return player
    
    targets = [Point(t.x, t.y) for t in level.iter_tiles() if spell.can_cast(t.x, t.y)]
    # IN full mode its ok to have no targets, but we expect them otherwise
    if not targets:
        assert(targets)
    return targets[-1]

def run_cast_test(spell, upg=False):
    level = Level(9, 9)
    player = Unit()
    player.max_hp = 6000
    player.team = TEAM_PLAYER
    # The 'player' will use this each turn instead of spell
    player.add_spell(SimpleMeleeAttack(1))
    player.add_spell(spell)

    # For logging stuff
    level.player_unit = player

    # Add a spent flameburst for mystic memory or other 0 charge things
    fb = FlameBurstSpell()
    player.add_spell(fb)
    fb.cur_charges = 0

    level.add_obj(player, 1, 1)

    friend = Unit()
    friend.tags = [Tags.Living]
    friend.team = TEAM_PLAYER
    level.add_obj(friend, 1, 2)
    
    if upg:
        for upgrade in spell.spell_upgrades:
            player.apply_buff(upgrade)

    # Make a wall and a chasm for sblast and volcano and maybe other spells
    level.make_wall(1, 0)
    level.make_chasm(0, 1)

    setup_test_board(level)

    spell.modify_test_level(level)

    target = get_test_target(level, player, spell)
    
    print(target)
    level.act_cast(player, spell, target.x, target.y)
    for _ in range(10):
        # This only channels for one turn- thats fine?
        level.advance(full_turn=True)

def test_given_player_spells_when_cast_then_no_errors():
    # Given
    for upg in [False, True]:
        # To remake skills spells ect
        game = Game()
        for spell in reversed(game.all_player_spells):
            # When
            print(spell.name)
            run_cast_test(spell, upg)
            # Then (implicitly, no exception should be raised)

def test_given_rare_monsters_when_spawned_then_no_errors():
    # Given
    batch_size = 8
    i = 0
    monsters = list(rare_monsters)
    random.shuffle(monsters)
    while i * batch_size < len(rare_monsters):
        p1 = Unit()
        dtypes = [Tags.Dark, Tags.Physical, Tags.Arcane, Tags.Fire, Tags.Ice, Tags.Lightning]
        for tag in dtypes:
            zap = SimpleRangedAttack(damage=25, range=16, damage_type=tag)
            zap.radius = 3
            zap.cool_down = len(dtypes)
            p1.spells.append(zap)
            zap.beam = True

        p1.max_hp = 100000
        p1.team = TEAM_PLAYER
        p1.buffs.append(TeleportyBuff(radius=15, chance=.1))

        difficulty = 2
        gen = LevelGenerator(difficulty)
        
        gen.num_monsters = 7
        gen.num_generators = 2
        gen.num_open_spaces = 8
        gen.bosses = []

        for e in rare_monsters[i*batch_size:(i+1)*batch_size]:
            print(e[0]().name)
            gen.bosses.append(e[0]())

        gen.num_elites = 0

        # When
        level = gen.make_level()
        level.start_pos = gen.empty_spawn_points.pop()
        level.spawn_player(p1)

        for _ in range(80):
            level.advance(full_turn=True)

        # Then (implicitly, no exception should be raised)
        i += 1

def test_given_variant_monsters_when_spawned_then_no_errors():
    # Given
    monsters = list(rare_monsters)
    random.shuffle(monsters)
    for monster, var_list in variants.items(): 
        p1 = Unit()
        dtypes = [Tags.Dark, Tags.Physical, Tags.Arcane, Tags.Fire, Tags.Ice, Tags.Lightning]
        for tag in dtypes:
            zap = SimpleRangedAttack(damage=25, range=16, damage_type=tag)
            zap.radius = 3
            zap.cool_down = len(dtypes)
            p1.spells.append(zap)
            zap.beam = True

        p1.max_hp = 100000
        p1.team = TEAM_PLAYER
        p1.buffs.append(TeleportyBuff(radius=15, chance=.99))

        difficulty = 2
        gen = LevelGenerator(difficulty, None)
        
        gen.num_monsters = 7
        gen.num_generators = 2
        gen.num_open_spaces = 8
        gen.bosses = []

        for v in var_list:
            print(v[0]().name)
            gen.bosses.append(v[0]())

        gen.num_elites = 0

        # When
        level = gen.make_level()
        level.start_pos = gen.empty_spawn_points.pop()
        level.spawn_player(p1)

        for _ in range(35):
            level.advance(full_turn=True)
        
        # Then (implicitly, no exception should be raised)

def test_given_trials_when_run_then_no_errors():
    # Given
    for trial in all_trials:
        # When
        print("Testing trial: %s" % trial.name)
        game = Game(save_enabled=True, mutators=trial.mutators, trial_name=trial.name)
        game.p1.is_player_controlled = False
        game.p1.add_spell(SimpleRangedAttack(damage=10, damage_type=Tags.Physical, range=5))

        for _ in range(25):
            game.cur_level.advance(full_turn=True)
        # Then (implicitly, no exception should be raised)

def test_given_weekly_mods_when_run_then_no_errors():
    # Given
    for mod in weekly_mods:
        # When
        print("Testing mutator: %s" % mod.description)
        game = Game(mutators=[mod])
        game.p1.is_player_controlled = False

        game.p1.add_spell(SimpleRangedAttack(damage=10, damage_type=Tags.Physical, range=5))

        for _ in range(25):
            game.cur_level.advance(full_turn=True)
        # Then (implicitly, no exception should be raised)

def test_given_monsters_when_checking_assets_then_sprites_exist():
    # Given
    to_check = []
    for m, _ in spawn_options:
        to_check.append(m())

    for monster, var_list in variants.items():
        for v in var_list:
            to_check.append(v[0]())

    for m, _, _, _, _ in rare_monsters:
        to_check.append(m())

    print(len(to_check))
    
    # When & Then
    for m in to_check:
        path = os.path.join('rl_data', 'char', m.get_asset_name() + '.png')
        assert(os.path.exists(path))

if __name__ == "__main__":
    # test_given_player_spells_when_cast_then_no_errors() # This one takes a long time
    test_given_rare_monsters_when_spawned_then_no_errors()
    test_given_variant_monsters_when_spawned_then_no_errors()
    test_given_trials_when_run_then_no_errors()
    test_given_weekly_mods_when_run_then_no_errors()
    test_given_monsters_when_checking_assets_then_sprites_exist()
    print("All content smoke tests passed!")
