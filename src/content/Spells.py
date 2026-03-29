from Level import *

from Monsters import *

from copy import copy

import math

import itertools

import text

import BossSpawns

from spells import *

def InfernoCannon():
	unit = Unit()
	unit.tags = [Tags.Construct, Tags.Metallic, Tags.Fire]
	unit.max_hp = 24
	unit.name = "Inferno Cannon"
	unit.asset_name = "goblin_cannon"
	unit.stationary = True

	unit.resists[Tags.Physical] = 50
	unit.resists[Tags.Fire] = -100

	cannonball = SimpleRangedAttack(damage=11, range=12, radius=2, damage_type=[Tags.Physical, Tags.Fire])
	cannonball.name = "Cannon Blast"
	unit.spells = [cannonball]

	unit.buffs.append(DeathExplosion(damage=30, damage_type=Tags.Fire, radius=3))
	return unit

def SiegeGolem():
	unit = SiegeOperator(InfernoCannon)
	unit.name = "Golem Siege Mechanic"
	unit.asset_name = "golem"

	unit.max_hp = 25
	unit.tags = [Tags.Metallic, Tags.Construct]
	return unit

all_player_spell_constructors = [
	#FlameTongue,
	#SparkSpell,
	FireballSpell, 
	LightningBoltSpell,
	AnnihilateSpell,
	LightningFormSpell,
	MegaAnnihilateSpell,
	Teleport,
	BlinkSpell,
	VoidBeamSpell,
	ThunderStrike,
	#GiantStrengthSpell,
	ChaosBarrage,
	DispersalSpell,
	PetrifySpell,
	SummonWolfSpell,
	#SummonDireWolfSpell,
	SummonGiantBear,
	FeedingFrenzySpell,
	StormSpell,
	ThornyPrisonSpell,
	FlameStrikeSpell,
	BloodlustSpell,
	HealMinionsSpell,
	RegenAuraSpell,
	VoidOrbSpell,
	Dominate,
	FlameGateSpell,
	EyeOfFireSpell,
	EyeOfLightningSpell,
	EyeOfIceSpell,
	NightmareSpell,
	CockatriceSkinSpell,
	WatcherFormSpell,
	ImpGateSpell,
	LightningHaloSpell,
	ArcaneVisionSpell,
	ArcaneDamageSpell,
	FlameBurstSpell,
	SummonFireDrakeSpell,
	SummonStormDrakeSpell,
	SummonVoidDrakeSpell,
	SummonIceDrakeSpell,
	ChainLightningSpell,
	DeathBolt,
	TouchOfDeath,
	SealFate,
	WheelOfFate,
	Volcano,
	UnderworldPortal,
	SummonEarthElemental,
	CallSpirits,
	MysticMemory,
	#ConjureMemories,
	Permenance,
	DeathGazeSpell,
	MagicMissile,
	MindDevour,
	DeathShock,
	MeltSpell,
	DragonRoarSpell,
	ProtectMinions,
	WordOfChaos,
	WordOfUndeath,
	WordOfBeauty,
	SummonFloatingEye,
	EyeOfRageSpell,
	#ChimeraFarmiliar,
	ArcLightning,
	Flameblast,
	PoisonSting,
	SummonBlueLion,
	DeathCleaveSpell,
	MulticastSpell,
	FaeCourt,
	RingOfSpiders,
	WordOfMadness,
	HolyBlast,
	HolyFlame,
	AngelicChorus,
	HeavensWrath,
	BestowImmortality,
	SoulTax,
	HolyShieldSpell,
	BlindingLightSpell,
	FlockOfEaglesSpell,
	#FlamingSwordSpell,
	HeavenlyIdol,
	SummonGoldDrakeSpell,
	SummonSeraphim,
	SummonArchon,
	PainMirrorSpell,
	PyrostaticPulse,
	#ThunderStones,
	#FireStones,  
	VoidRip,
	ShieldSiphon,
	VoidMaw,
	Darkness,
	HallowFlesh,
	CantripCascade,
	ConductanceSpell,
	InvokeSavagerySpell,
	MeteorShower,
	ShrapnelBlast,
	PlagueOfFilth,
	SearingOrb,
	BallLightning,
	OrbControlSpell,
	GlassOrbSpell,
	SummonFieryTormentor,
	StoneAuraSpell,
	DispersionFieldSpell,
	SummonKnights,
	ToxinBurst,
	ToxicSpore,
	#AmplifyPoisonSpell,
	IgnitePoison,
	#VenomBeast,
	SummonSpiderQueen,
	Freeze,
	Iceball,
	BlizzardSpell,
	SummonFrostfireHydra,
	StormNova,
	DeathChill,
	SummonIcePhoenix,
	WordOfIce,
	FrozenOrbSpell,
	#IceWeave,
	#ShatterShards,
	Icicle,
	IceWind,
	IceWall,
	BoneBarrageSpell,
	EarthquakeSpell,
	SearingSealSpell,
	SoulSwap,
	PuritySpell,
	TwilightGazeSpell,
	SlimeformSpell,
	Blazerip,
	IceVortex,
	RestlessDead,
	#GustOfWind,
	PyrostaticHexSpell,
	SpikeballFactory,
	MercurizeSpell,
	MagnetizeSpell,
	SilverSpearSpell,
	SummonSiegeGolemsSpell,
	LightningSpire,
	EssenceFlux,
	FaehauntGardenSpell,
	#DisintegrationCascadeSpell,
	FurnaceOfSorcerySpell,
	GoldSkullSummonSpell,
	WyrmEggs,
	#DeathchillConjuringSpell,
	MoonGlaive,
	CarnivalOfPain,
	DreamwalkSpell,
	MassCalcification,
	ScourgeSpell,
	ImmolateSpell,
	ArmeggedonBlade,
	Bonespear,
	WormOffering,
	HagSummon,
	BloodGolemSpell,
	BloodTapSpell,
	RitualOfRevelation,
	DevourFlesh,
	Bloodshift,
	FleshFiendSpell,
	HelgateSpell,
	HordeOfHalfmen,
	#WitchCoven,
	#SatyrCoven,
	IdolOfBurningHunger,
	GoatOffering,
	DrainPulse,
	SummonWizard,
	BrainSeedSpell,
	SoulWindSpell,
	StampedeFormSpell,
	ChannelMalevolence,
	#GiftOfLycanthropy,
	#BloodflameSpell,
	EnergyCascadeSpell,
	WaveOfDread,
	RainStormSpell,
	StarwhaleDream,
]

def make_player_spells():
	all_player_spells = []

	for c in all_player_spell_constructors:
		s = c()
	#	if Tags.Chaos not in s.tags and Tags.Holy not in s.tags and Tags.Word not in s.tags:
		all_player_spells.append(s)

	unit = Unit()
	for spell in all_player_spells:
		unit.add_spell(spell)

	# Insist that all spells are spells (to catch mod bugs mostly)
	for spell in all_player_spells:
		if not isinstance(spell, Spell):
			print(spell.name)
			assert(isinstance(spell, Spell))

	# Insist that no spells have none descs, a common bug
	for spell in all_player_spells:
		if not spell.get_description():
			print(spell.name)
			assert(spell.get_description())

	# Insist that no spells have no tags
	for spell in all_player_spells:
		if not spell.level or not len(spell.tags):
			print(spell.name)
			assert(spell.level)
			assert(len(spell.tags))

	# Insist that the spell has consistant desc
	for spell in all_player_spells:
		if spell.description:
			print(spell.name)
			assert(spell.description == spell.get_description())

	# Insist that all extra tooltips exist
	for spell in all_player_spells:
		for tt_obj in spell.get_extra_examine_tooltips():
			if not tt_obj:
				print(spell)
				assert(tt_obj)

	# sort by total req levels
	all_player_spells.sort(key=lambda s: (s.level, s.name))

	return all_player_spells

if __name__ == '__main__':
	spells = make_player_spells()


	num_bads = 0
	for s in spells:
		bad = False
		if len(s.upgrades) != 3:
			bad = True

		for u in s.spell_upgrades:
			if u.name in attr_colors.keys():
				bad = True

		if bad:
			print(s.name)
			for u in s.upgrades:
				print('   ' + u)
			num_bads += 1

	print("Bads: %d" % num_bads)

