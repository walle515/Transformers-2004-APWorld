from dataclasses import dataclasses

from Options import Choice, OptionGroup, PerGameCommonOptions, Range, Toggle, Deathlink



############### GOAL OPTIONS #################

class GoalOption(Choice):
    """
    Can choose between Unicron Killed or All Bosses Killed.
    (All Bosses includes completing Alaska)
    """
    display_name = "Goal Option"
    
    option_Unicron = 0
    option_Bosses = 1
    
    default = option_Unicron


class MiniconCount(Range):
    """
    How many minicons are needed to unlock the Unicron Fight
    """
    display_name = "Minicon Count"
    
    range_start = 20
    range_end = 40
    default = 30
    
    



############### GAMEPLAY OPTIONS #################

class LogicDifficulty(Choice):
    """
    Default: Vanilla Game Logic
    Easy Skips: Easy Transform Skips, Dash Skips, and Damage Boosts are in Logic
    Hard Skips: Hard Transform Skips, Dash Skips, Damage Boosts are in logic, as well as IGL, Starship Skip and some Pacific Island without Slipstream
    """
    display_name = "Logic Difficulty"
    
    option_Default = 0
    option_Easy_Skips = 1
    option_Hard_Skips = 2
    
    default = option_Default
    

class AddBossLocations(Toggle):
    """
    Boss Fights are locations to check, not just level unlocks
    """
    display_name = "Add Boss Locations"
    
    
class TrapChance(Range):
    """
    Percentage chance to have a trap instead of a random filler
    """
    display_name = "Trap Chance"
    
    range_start = 0
    range_end = 99
    default = 0
    

class AddStartingLocation(Toggle):
    """
    Adds a location at spawn of the first level (including randomized)
    """
    display_name = "Add Starting Location"
    
    
class RandomizeLevels(Toggle):
    """
    Randomize the order of the levels.
    This creates level unlock items and adds boss fights as checks
    """
    display_name = "Randomize Levels"
    
    
class BunkersNotProgressive(Toggle):
    """
    True: Bunkers wont have progression or trap items, just useful or filler items
    False: Bunkers can have any kind of item
    """
    display_name = "Bunkers Not Progressive"
    
    
class VisibleProgressionItems(Toggle):
    """
    Changes how items appear in the game
    Off: Items for other games show as datacons only
    On: Items for other games can be minicons if they are progression or trap
    """
    display_name = "Visible Progression Items"
    
    


############### EXTRA OPTIONS #################

class RandomizeStats(Toggle):
    """
    Randomize the stats of the Autobots
    """
    display_name = "Randomize Stats"
    
    
class RandomizeMiniconLevels(Toggle):
    """
    Randomize the power level of each minicon
    """
    display_name = "Randomize Minicon Power Levels"


class BalanceMiniconLevels(Toggle):
    """
    If checked, the minicon's power level will be 
    within 1 of its original level (wont go higher than 4).
    Only used with Randomize Minicon Power Levels
    """
    display_name = "Balance Minicon Power Levels"
    
    
class RandomizeMiniconColors(Toggle):
    """
    Randomize the team color for each minicon
    """
    display_name = "Randomize Minicon Team Colors"


class BalanceMiniconColors(Toggle):
    """
    Balances the number of minicons in each team color.
    Only used with Randomized Minicon Team Colors
    """
    display_name = "Balance Minicon Team Colors"
    
    


############### DEBUG OPTIONS #################

class DebugMode(Toggle):
    """
    Toggles Debug print statements
    """
    display_name = "Debug Mode"
    





############### OPTIONS CLASS #################
@dataclass
class Transformers04Options(PerGameCommonOptions):
    trap_chance: TrapChance
    minicon_count: MiniconCount
    add_starting_location: AddStartingLocation
    goal_option: GoalOption
    logic_difficulty: LogicDifficulty
    randomize_levels: RandomizeLevels
    randomize_stats: RandomizeStats
    randomize_mini_power: RandomizeMiniconLevels
    balance_minicon_levels: BalanceMiniconLevels
    randomize_mini_color: RandomizeMiniconColors
    balance_minicon_colors: BalanceMiniconColors
    visible_progression_items: VisibleProgressionItems
    debug_mode: DebugMode
    death_link: DeathLink
    bunkers_not_progressive: BunkersNotProgressive
    add_boss_locations: AddBossLocations





############### OPTIONS GROUPS #################

option_groups = [
    OptionGroup(
        "Goal Options",
        [GoalOption, MiniconCount, DeathLink],
    ),
    OptionGroup(
        "Gameplay Options",
        [   
            LogicDifficulty,
            AddBossLocations,
            TrapChance,
            AddStartingLocation, 
            RandomizeLevels, 
            BunkersNotProgressive,
            VisibleProgressionItems
        ],
    ),
    OptionGroup(
        "Extra Options",
        [   
            RandomizeStats, 
            RandomizeMiniconLevels, 
            BalanceMiniconLevels,
            RandomizeMiniconColors,
            BalanceMiniconColors
        ],
     ),
     OptionGroup(
        "Debug Options",
        [
            DebugMode
        ]
     )
]





############### OPTION PRESETS #################

option_presets = {
    "Standard":{
        "goal_option": GoalOption.option_Unicron,
        "minicon_count": 30,
        "add_starting_location": False,
        "trap_chance": 0,
        "randomize_levels": False,
        "randomize_stats": False,
        "randomize_mini_power": False,
        "balance_minicon_levels": False,
        "randomize_mini_color": False,
        "balance_minicon_colors": False,
        "visible_progression_items": True,
        "death_link": False,
        "debug_mode": False,
        "bunkers_not_progressive": False,
        "logic_difficulty": LogicDifficulty.option_Default,
        "add_boss_locations": False
    },
    "Rando":{
        "goal_option": GoalOption.option_Unicron,
        "minicon_count": 30,
        "add_starting_location": True,
        "trap_chance": 25,
        "randomize_levels": True,
        "randomize_stats": True,
        "randomize_mini_power": True,
        "balance_minicon_levels": False,
        "randomize_mini_color": True,
        "balance_minicon_colors": False,
        "visible_progression_items": False,
        "death_link": False,
        "debug_mode": False,
        "bunkers_not_progressive": True,
        "logic_difficulty": LogicDifficulty.option_Easy_Skips,
        "add_boss_locations": True
    },
    "Hard Mode":{
        "goal_option": GoalOption.option_Bosses,
        "minicon_count": 40,
        "add_starting_location": True,
        "trap_chance": 75,
        "randomize_levels": True,
        "randomize_stats": False,
        "randomize_mini_power": False,
        "balance_minicon_levels": False,
        "randomize_mini_color": False,
        "balance_minicon_colors": False,
        "visible_progression_items": False,
        "death_link": True,
        "debug_mode": False,
        "bunkers_not_progressive": True,
        "logic_difficulty": LogicDifficulty.option_Hard_Skips,
        "add_boss_locations": False
    },
    "Boss Fighter":{
        "goal_option": GoalOption.option_Bosses,
        "minicon_count": 30,
        "add_starting_location": True,
        "trap_chance": 0,
        "randomize_levels": False,
        "randomize_stats": False,
        "randomize_mini_power": False,
        "balance_minicon_levels": False,
        "randomize_mini_color": False,
        "balance_minicon_colors": False,
        "visible_progression_items": True,
        "death_link": False,
        "debug_mode": False,
        "bunkers_not_progressive": True,
        "logic_difficulty": LogicDifficulty.option_Default,
        "add_boss_locations": False
    },
    
}