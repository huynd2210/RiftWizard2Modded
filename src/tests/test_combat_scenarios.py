import sys
import os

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

def test_given_cyclops_and_goblin_when_cyclops_acts_then_bat_mechanic_works_as_expected():
    # Given
    level = Level(5, 5)
    cyclops = RedCyclops()
    player = Unit()
    player.max_hp = 100
    player.team = TEAM_PLAYER
    player.stationary = True
    level.player_unit = player
    goblin = Goblin()

    level.add_obj(cyclops, 0, 0)
    level.add_obj(goblin, 0, 1)
    level.add_obj(player, 4, 4)

    for t in level.iter_tiles():
        if not t.unit:
            level.make_chasm(t.x, t.y)

    # When: Nothing should happen, no room to hit goblin
    level.advance(full_turn=True)

    # Then
    assert(goblin.cur_hp == goblin.max_hp)
    assert(player.cur_hp == player.max_hp)

    # When: Put a place to hit the goblin to
    level.make_floor(3, 4)
    level.advance(full_turn=True)

    # Then
    assert(goblin.x == 3)
    assert(goblin.y == 4)
    assert(player.cur_hp < player.max_hp)

    # When: Put the player next to the cyclops
    player.cur_hp = player.max_hp
    level.act_move(player, 0, 1, teleport=True)
    level.make_chasm(3, 4)
    level.advance(full_turn=True)

    # Then
    assert(player.x == player.y == 4)
    assert(player.cur_hp < player.max_hp)

    # When: Put the player next to cyclops and remove bat point
    player.cur_hp = player.max_hp
    level.act_move(player, 0, 1, teleport=True)
    level.make_chasm(4, 4)
    level.advance(full_turn=True)

    # Then
    assert(player.x == 0)
    assert(player.y == 1)
    assert(player.cur_hp < player.max_hp)

def test_given_nine_the_cat_when_killed_then_revives_nine_times():
    # Given
    level = Level(5, 5)
    cat = NineTheCat()
    level.add_obj(cat, 0, 0)
    
    for t in level.iter_tiles():
        if not t.unit:
            level.make_chasm(t.x, t.y)

    # When
    cat.kill()
    level.advance(full_turn=True)
    
    # Then
    assert(cat.cur_hp > 0)
    assert(cat.is_alive())

    # When
    cat.kill()
    level.make_floor(4, 4)
    level.make_chasm(0, 0)
    level.advance(full_turn=True)
    
    # Then
    assert(cat.cur_hp > 0)
    assert(cat.is_alive())
    assert(cat.x == cat.y == 4)

    # When
    level.make_floor(0, 0)
    level.make_floor(0, 1)

    for _ in range(8):
        assert(cat.cur_hp > 0)
        assert(cat.is_alive())
        cat.kill()
        level.advance(full_turn=True)

    # Then
    assert(cat.cur_hp == 0)
    assert(not cat.is_alive())
    assert(len(level.units) == 0)
    for t in level.iter_tiles():
        assert(not t.unit)

def test_given_two_units_when_combat_occurs_then_damage_is_predictable():
    # Given
    level = Level(5, 5)
    u1 = Unit()
    u1.max_hp = 10
    u1.spells = [SimpleRangedAttack(damage=5, range=5)]
    u1.team = TEAM_PLAYER

    u2 = Unit()
    u2.max_hp = 10
    u2.spells = [SimpleRangedAttack(damage=5, range=5)]
    u2.team = TEAM_ENEMY

    level.add_obj(u1, 0, 0)
    level.add_obj(u2, 3, 3)

    # When
    level.advance(full_turn=True)
    
    # Then
    assert(u1.cur_hp == u2.cur_hp == 5)

def test_given_apep_when_combat_lasts_long_then_no_errors():
    # Given
    print("Running test")
    level = Level(33, 33)
    u1 = Unit()
    level.gen_params = LevelGenerator(19)
    u1.max_hp = 100000
    u1.team = TEAM_PLAYER
    level.player_unit = u1

    u2 = Apep()
    u2.team = TEAM_ENEMY

    level.add_obj(u1, 0, 0)
    level.add_obj(u2, 25, 25)

    # When
    turns = 35
    for i in range(turns):
        level.advance(full_turn=True)
        print("Mordred turn: %d" % i)
    
    # Then (implicitly, no exception should be raised)

def test_given_many_monsters_when_berserk_then_battle_royale_completes():
    # Given
    game = Game(generate_level=False)
    game.p1.cur_hp = 100000000
    game.p1.max_hp = 100000000

    # Do it 3 times since theres lots of randomness
    for _ in range(3):
        # When
        monsters = [s[0]() for s in spawn_options]
        i = 0
        for t in game.cur_level.iter_tiles():
            i += 1
            if not monsters:
                break
            if t.unit:
                continue
            cur_monster = monsters.pop()
            cur_monster.team = [TEAM_PLAYER, TEAM_ENEMY][i % 2]
            game.cur_level.add_obj(cur_monster, t.x, t.y)
            cur_monster.apply_buff(BerserkBuff())

        for i in range(2500):
            if game.is_awaiting_input():
                game.try_pass()
            game.advance()    

        # Then
        for u in game.cur_level.units:
            print(u.name)

if __name__ == "__main__":
    test_given_cyclops_and_goblin_when_cyclops_acts_then_bat_mechanic_works_as_expected()
    test_given_nine_the_cat_when_killed_then_revives_nine_times()
    test_given_two_units_when_combat_occurs_then_damage_is_predictable()
    test_given_apep_when_combat_lasts_long_then_no_errors()
    test_given_many_monsters_when_berserk_then_battle_royale_completes()
    print("All combat scenario tests passed!")
