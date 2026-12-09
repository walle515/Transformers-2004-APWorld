ITEM_NAME_TO_ID: dict[str,int] = {
    #"Blaster": 1,
    "Skirmish": 2,
    "Firefight": 3,
    "Aftershock": 4,
    "Sparkjump": 5,
    "Jumpstart": 6,
    "Overwatch": 7,
    "Aurora": 8,
    "Corona": 9,
    #"UltimatePrimary": 10,
    "Flashbang": 11,
    "Hailstorm": 12,
    "Knockdown": 15,
    "Airburst": 16,
    "Slapshot": 17,
    "Lock-on": 18,
    "Watchdog": 19,
    "Claymore": 20,
    "Lookout": 21,
    "Twister": 22,
    #"UltimateR1": 23,
    "Shockpunch": 24,
    "Slipstream": 25,
    #"UltimateGlide": 26,
    "Discord": 27,
    "Safeguard": 28,
    "Bulletproof": 29,
    "Stronghold": 30,
    "Highgear": 31,
    "Smackdown": 33,
    "Shieldwall": 34,
    "Hawkeye": 35,
    "Deflector": 36,
    "Fullspeed": 37,
    "Pressurepoint": 38,
    "Shepherd": 39,
    "Rangefinder": 40,
    "Kickback": 41,
    "Covert": 42,
    "Tractor": 43,
    #"UltimateShield": 44,
    "Buildup": 45,
    "Comeback": 46,
    "Highjump": 47,
    "Failsafe": 48,
    
    #Adding 50 for the Datacons, not sure if this order is correct or not, but what I am doing for now
    "Datacon (CharacterEnergon)": 51,
    "Datacon (RendersAutobots2)": 52,
    "Datacon (CardArtwork)": 53,
    "Datacon (DecepticloneSubmission)": 54,
    "Datacon (LeClezio1)": 55,
    "Datacon (RendersDecepticons2)": 56,
    "Datacon (ConceptArtDecepticlone)": 57,
    "Datacon (LeClezio2)": 58,
    "Datacon (TVSeriesThemeMusic)": 59,
    "Datacon (LevelStoryboardsAmazon)": 60,
    "Datacon (ArtPostcards)": 61,
    "Datacon (InstructionSheetOptimus)": 62,
    "Datacon (ConceptArtAutobots)": 63,
    "Datacon (MovieStills6)": 64,
    #"Datacon (MovieStills7)": 65,
    "Datacon (RendersDecepticon)": 66,
    "Datacon (ThemeRegurgitator)": 67,
    "Datacon (MiniComic1)": 68,
    "Datacon (MiniComic2)": 69,
    "Datacon (MiniComic3)": 70,
    "Datacon (MiniComic4)": 71,
    "Datacon (ProductionArtAmazon)": 72,
    "Datacon (ProductionArtAntarctica)": 73,
    "Datacon (ProductionArtDeepAmazon)": 74,
    "Datacon (ProductionArtMidAtlantic)": 75,
    "Datacon (ProductionArtAlaska)": 76,
    "Datacon (ProductionArtStarship)": 77,
    "Datacon (ProdcutionArtPacificIsland)": 78,
    "Datacon (ProductionArtAutobotHQ)": 79,
    "Datacon (RendersAutobots)": 80,
    "Datacon (RendersDecepticlone)": 81,
    "Datacon (RendersMiniCons)": 82,
    "Datacon (ToyProductionHotShot)": 83,
    "Datacon (ToyProductionOptimus)": 84,
    "Datacon (ToyProductionRedAlert)": 85,
    "Datacon (ToyProductionMinicons)": 86,
    "Datacon (ToyProductionCyclonus)": 87,
    "Datacon (ToyProductionStarscream)": 88,
    "Datacon (ToyProductionTidalWave)": 89,
    "Datacon (ToyProductionMegatron)": 90,
    "Datacon (RendersAutobots3)": 91,
    "Datacon (CGProductionSequence2)": 92,
    "Datacon (CGProductionSequence)": 93,
    "Datacon (InstructionSheetMegatron)": 94,
    "Datacon (InstructionSheetHotShot)": 95,
    "Datacon (RendersDecepticlone2)": 96,
    "Datacon (RendersDecepticlone3)": 97,
    "Datacon (RendersDecepticlone4)": 98,
    "Datacon (TVSpot1)": 99,
    "Datacon (TVSpot2)": 100,
    "Datacon (TVSpot3)": 101,
    "Datacon (TVSpot4)": 102,
    "Datacon (TVSpot5)": 103,
    "Datacon (InstructionSheetRedAlert)": 104,
    "Datacon (MovieStills1)": 105,
    "Datacon (MovieStills2)": 106,
    "Datacon (MovieStills3)": 107,
    "Datacon (MovieStills4)": 108,
    "Datacon (MovieStills5)": 109,
    "Datacon (Dropbox_Wishbone)": 110,
    "Datacon (ThemeDropbox)": 111,
    "Datacon (LaunchPhotos)": 112,
    "Datacon (ThemeOrchestral)": 113,
    
    #saw this on the pickup list, I assume this is the powerlink
    #"Melee Damage Enhance": 150,
    
    #adding this per a requirement in the world.py
    "Health Refill": 151,
    "Big Head (Next Level)": 152,
    "Stealth Trap": 153,
    "Freeze Trap": 154,
    #"Warp Trap": 155,
    
    #Level Unlocks
    "Amazon Level Unlock": 160,
    "Antarctica Level Unlock": 161,
    "Deep Amazon Level Unlock": 162,
    "Mid Atlantic Level Unlock": 163,
    "Alaska Level Unlock": 164,
    "Starship Level Unlock": 165,
    "Pacific Island Level Unlock": 166,
    "Cybertron Level Unlock": 167
}



# Every location must have a unique integer ID associated with it.
# We will have a lookup from location name to ID here that, in world.py, we will import and bind to the world class.
# Even if a location doesn't exist on specific options, it must be present in this lookup.

#location ids are the Location Indexes
LOCATION_NAME_TO_ID: dict[str,int] = {
    "Amazon-Claymore Cave": 1,
    "Amazon-Spire": 2,
    "Amazon-Neighboring Mountain": 3,
    "Amazon-Ravine Cliff Cave": 4,
    "Amazon-Pressurepoint's Corner": 5,
    "Amazon-Foot of the Mountain": 6,
    "Amazon-Mountain Ruins": 7,
    "Amazon-Before the Waterfall Bridge": 8,
    "Amazon-Spidertank Triplets": 9,
    "Amazon-Ruined Temple Alcove": 10,
    "Amazon-Forest before the Bridge": 11,
    "Amazon-Ruined Temple Ledge": 12,
    "Amazon-Forest before Firefight": 13,
    "Amazon-Tutorial Minicon": 14,
    "Amazon-Ruined Temple Courtyard": 15,
    "Amazon-Light Unit Party": 16,
    "Amazon-Hidden Cave": 17,
    "Amazon-Riverside Ledge": 18,
    "Amazon-Waterfall Base": 19,
    "Amazon-Forest after the Bridge": 20,
    "Amazon-Surprise": 21,
    "Amazon-Forgettable Location": 22,
    "Amazon-Medium Unit Party": 23,
    "Amazon-Forest Across from the Basin 1": 24,
    "Amazon-Forest Across from the Basin 2": 25,
    "Antarctica-Rock of Power": 1026,
    "Antarctica-Research Base Office 1": 1027,
    "Antarctica-Midfield Beacon": 1028,
    "Antarctica-Hide-and-Seek Champion": 1029,
    "Antarctica-Research Base Containers 1": 1030,
    "Antarctica-Research Base Containers 2": 1031,
    "Antarctica-Research Base Office 3": 1032,
    "Antarctica-Crashed Icebreaker": 1033,
    "Antarctica-Research Center Hangar": 1034,
    "Antarctica-Beachfront Property": 1035,
    "Antarctica-Crashed Plane": 1036,
    "Antarctica-Research Base Office 4": 1037,
    "Antarctica-Crevasse Field Overlook": 1038,
    "Antarctica-Lonely Island": 1039,
    "Antarctica-Research Base Office 2": 1040,
    "Antarctica-Across the Field": 1041,
    "Deep Amazon-Island Altar": 2042,
    "Deep Amazon-Top of the Temple": 2043,
    "Deep Amazon-Spawn Ledge": 2044,
    "Deep Amazon-Waterfall Rock": 2045,
    "Deep Amazon-Jungle Ruins": 2046,
    "Deep Amazon-Patrolling Dropship": 2047,
    "Deep Amazon-Jungle Village Outskirts": 2048,
    "Deep Amazon-Field before the Bridge": 2049,
    "Deep Amazon-Temple Climb": 2050,
    "Deep Amazon-Mid-Jungle Ditch": 2051,
    "Deep Amazon-Village at the Foot of the Hill": 2052,
    "Deep Amazon-Jungle Village Warpgate": 2053,
    "Deep Amazon-Temple Dead End": 2054,
    "Deep Amazon-Temple Pool": 2055,
    "Deep Amazon-Antechamber Alcove": 2056,
    "Deep Amazon-Forest before the Bridge": 2057,
    "Deep Amazon-Antechamber": 2058,
    "Deep Amazon-Temple Side-Path": 2059,
    "Deep Amazon-Behind the Temple": 2060,
    "Mid Atlantic-Vanilla Progression": 3061,
    "Mid Atlantic-Distant Island": 3062,
    "Mid Atlantic-Pinnacle Rock": 3063,
    "Mid Atlantic-Atoll": 3064,
    "Alaska-Mountaintop": 4069,
    "Alaska-Small Forest": 4070,
    "Alaska-Cave's Far Ledge": 4071,
    "Alaska-Cave's Right Fork": 4072,
    "Alaska-Cave's Left Fork": 4073,
    "Alaska-Cave's Pool": 4074,
    "Alaska-Along the Canyon": 4075,
    "Alaska-Ocean Overlook": 4076,
    "Alaska-Hidden Hill": 4077,
    "Alaska-Canyon Clearing Ledge 1": 4078,
    "Alaska-Battlefield": 4079,
    "Alaska-Canyon Clearing Ledge 2": 4080,
    "Alaska-Dropship Island": 4081,
    "Alaska-Peninsula": 4082,
    "Alaska-Escape": 4083,
    "Alaska-Hillside": 4084,
    "Starship-Start of the Climb": 5085,
    "Starship-First Steps": 5086,
    "Starship-Main Elevator": 5087,
    "Starship-Sideways Elevator": 5088,
    "Starship-Lower Dropship": 5089,
    "Starship-Bait": 5090,
    "Starship-Free Space": 5091,
    "Starship-Across the Gap": 5092,
    "Starship-Early Gift": 5093,
    "Starship-Bridge": 5094,
    "Starship-Top of the Crashed Ship": 5096,
    "Starship-Dropdown 1": 5097,
    "Starship-Risky Jump": 5098,
    "Starship-Rock 1": 5099,
    "Starship-Middle Dropship": 5100,
    "Starship-Dropdown 2": 5101,
    "Starship-Rock 2": 5102,
    "Starship-Rock 3": 5103,
    "Starship-Rock 4": 5104,
    "Pacific Island-Small Silo": 6105,
    "Pacific Island-Moai": 6106,
    "Pacific Island-Back of the Volcano": 6107,
    "Pacific Island-Volcano Path": 6108,
    "Pacific Island-Lighthouse": 6109,
    "Pacific Island-Waterfall Climb": 6110,
    "Pacific Island-Stronghold Ledge": 6111,
    "Pacific Island-High Volcano Ledge": 6112,
    "Pacific Island-Forest Basin": 6113,
    "Pacific Island-Hidden Ledge": 6114,
    "Pacific Island-Above the Waterfall": 6115,
    "Pacific Island-Large Silo": 6116,
    "Pacific Island-Small Island": 6117,
    "Pacific Island-Bunker Plateau 2: Room": 6118,
    "Pacific Island-Bunker Plateau 3: Tower": 6119,
    "Pacific Island-Bunker Moai 2: Maze": 6120,
    "Pacific Island-Bunker Plateau 1: Maze": 6121,
    "Pacific Island-Bunker Lighthouse 3: Room": 6122,
    "Pacific Island-Bunker Moai 1: Bridge": 6123,
    "Pacific Island-Bunker Lighthouse 1: Bridge": 6124,
    "Pacific Island-Bunker Moai 3: Room": 6125,
    "Pacific Island-Bunker Lighthouse 2: Tower": 6126,
    "Beginner Location": 999,
    
    #Boss Defeats
    "Amazon Boss": 9001,
    "Antarctica Boss": 9002,
    "Deep Amazon Boss": 9003,
    "Mid Atlantic Boss": 9004,
    "Alaska Complete": 9005,
    "Starship Boss": 9006,
    "Pacific Island Boss": 9007
}


# linked location's ID : Original Location's ID
Linked_Locations = {
    3065 : 3061,
    3066 : 3062,
    3068 : 3063,
    3067 : 3064,
    5095 : 5094,
    1999 : 999,
    2999 : 999,
    3999 : 999,
    4999 : 999,
    5999 : 999,
    6999 : 999,
}


Reverse_Linked_Locations = {
    3061 : 3065,
    3062 : 3066,
    3063 : 3068,
    3064 : 3067,
    5094 : 5095,
}



Level_Name = {
    0 : "Amazon",
    1 : "Antarctica",
    2 : "Deep Amazon",
    3 : "Mid Atlantic",
    4 : "Alaska",
    5 : "Starship",
    6 : "Pacific Island",
    7 : "Cybertron"
}



Level_Unlocks = [
    "Amazon Level Unlock",
    "Antarctica Level Unlock",
    "Deep Amazon Level Unlock",
    "Mid Atlantic Level Unlock",
    "Alaska Level Unlock",
    "Starship Level Unlock",
    "Pacific Island Level Unlock",
    "Cybertron Level Unlock"
]



Boss_Locations = [
    9001,
    9002,
    9003,
    9004,
    9005,
    9006,
    9007
]


#adds 3 when outputing the file, so minicon ID is actually 16
Archipelago_Minicon_ID = 13
#subtracts 50 when outputting, so datacon ID is actually 15
Archipelago_Datacon_ID = 65


Minicons = [
    #"Blaster",
    "Skirmish",
    "Firefight",
    "Aftershock",
    "Sparkjump",
    "Jumpstart",
    "Overwatch",
    "Aurora",
    "Corona",
    #"UltimatePrimary",
    "Flashbang",
    "Hailstorm",
    "Knockdown",
    "Airburst",
    "Slapshot",
    "Lock-on",
    "Watchdog",
    "Claymore",
    "Lookout",
    "Twister",
    #"UltimateR1",
    "Shockpunch",
    "Slipstream",
    #"UltimateGlide",
    "Discord",
    "Safeguard",
    "Bulletproof",
    "Stronghold",
    "Highgear",
    "Smackdown",
    "Shieldwall",
    "Hawkeye",
    "Deflector",
    "Fullspeed",
    "Pressurepoint",
    "Shepherd",
    "Rangefinder",
    "Kickback",
    "Covert",
    "Tractor",
    #"UltimateShield"
    "Buildup",
    "Comeback",
    "Highjump",
    "Failsafe"
]

Start_Progressive_Items = [
    #"Blaster",
    "Skirmish",
    "Firefight",
    "Aftershock",
    "Sparkjump",
    "Jumpstart",
    "Overwatch",
    "Aurora",
    "Corona",
    #"UltimatePrimary",
    "Flashbang",
    "Hailstorm",
    "Knockdown",
    "Airburst",
    "Slapshot",
    "Lock-on",
    "Watchdog",
    "Claymore",
    "Lookout",
    "Twister",
    #"UltimateR1",
    "Shockpunch",
    "Slipstream",
    #"UltimateGlide",
    "Discord",
    "Safeguard",
    "Bulletproof",
    "Stronghold",
    "Highgear",
    "Smackdown",
    "Shieldwall",
    "Hawkeye",
    "Deflector",
    "Fullspeed",
    "Pressurepoint",
    "Shepherd",
    "Rangefinder",
    "Kickback",
    "Covert",
    "Tractor",
    #"UltimateShield"
    "Buildup",
    "Comeback",
    "Highjump",
    "Failsafe",
    "Amazon Level Unlock",
    "Antarctica Level Unlock",
    "Deep Amazon Level Unlock",
    "Mid Atlantic Level Unlock",
    "Alaska Level Unlock",
    "Starship Level Unlock",
    "Pacific Island Level Unlock",
    "Cybertron Level Unlock"
]


Explosive_Minicons = {
    "Claymore",
    "Failsafe",
    "Flashbang",
    "Hailstorm",
    "Lock-on",
    "Watchdog",
    "Slapshot"
}



Explosive_Locations = [
    "Antarctica-Research Base Office 1",
    "Antarctica-Research Base Containers 1",
    "Antarctica-Research Base Containers 2",
    "Antarctica-Research Base Office 3",
    "Antarctica-Research Base Office 4",
    "Antarctica-Research Base Office 2"
]

Slipstream_Locations = [
    "Amazon-Spire",
    "Amazon-Neighboring Mountain",
    "Amazon-Ravine Cliff Cave",
    "Amazon-Surprise",
    "Amazon-Forgettable Location",
    "Amazon-Medium Unit Party",
    "Amazon-Forest Across from the Basin 1",
    "Amazon-Forest Across from the Basin 2",
    "Antarctica-Midfield Beacon",
    "Antarctica-Lonely Island",
    "Deep Amazon-Island Altar",
    "Deep Amazon-Spawn Ledge",
    "Deep Amazon-Waterfall Rock",
    "Deep Amazon-Patrolling Dropship",
    "Mid Atlantic-Distant Island",
    "Alaska-Dropship Island",
    "Pacific Island-Moai",
    "Pacific Island-Back of the Volcano",
    "Pacific Island-Volcano Path",
    "Pacific Island-Lighthouse",
    "Pacific Island-Waterfall Climb",
    "Pacific Island-Stronghold Ledge",
    "Pacific Island-High Volcano Ledge",
    "Pacific Island-Hidden Ledge",
    "Pacific Island-Above the Waterfall",
    "Pacific Island-Small Island",
    "Pacific Island-Bunker Plateau 2: Room",
    "Pacific Island-Bunker Plateau 3: Tower",
    "Pacific Island-Bunker Moai 2: Maze",
    "Pacific Island-Bunker Plateau 1: Maze",
    "Pacific Island-Bunker Lighthouse 3: Room",
    "Pacific Island-Bunker Moai 1: Bridge",
    "Pacific Island-Bunker Lighthouse 1: Bridge",
    "Pacific Island-Bunker Moai 3: Room",
    "Pacific Island-Bunker Lighthouse 2: Tower",
    "Pacific Island Boss"
]

Slipstream_Explosive = [
    "Pacific Island-Small Silo",
    "Pacific Island-Large Silo"
]

Highjump_Locations = [
    "Antarctica-Rock of Power",
    "Deep Amazon-Temple Pool",
    "Deep Amazon-Antechamber Alcove",
    "Alaska-Mountaintop",
    "Alaska-Cave's Right Fork",
    "Alaska-Cave's Left Fork",
    "Alaska-Cave's Pool",
    "Alaska-Escape",
    "Starship-Start of the Climb",
    "Starship-First Steps",
    "Starship-Main Elevator",
    "Starship-Sideways Elevator",
    "Starship-Lower Dropship",
    "Starship-Bait",
    "Starship-Free Space",
    "Starship-Across the Gap",
    "Starship-Early Gift",
    "Starship-Bridge",
    "Starship-Top of the Crashed Ship",
    "Starship-Dropdown 1",
    "Starship-Risky Jump",
    "Starship-Middle Dropship",
    "Starship-Dropdown 2",
    "Starship-Rock 3",
    "Starship Boss",
    "Alaska Complete"
]

Slipstream_Highjump = [
    "Alaska-Cave's Far Ledge"
]

Starship_Tall_Rocks = [
    "Starship-Rock 1",
    "Starship-Rock 2",
    "Starship-Rock 4",
]


game_codes = [
    "SLUS-20668",
    
]


Bunker_Locations = [
    "Pacific Island-Bunker Plateau 2: Room",
    "Pacific Island-Bunker Plateau 3: Tower",
    "Pacific Island-Bunker Moai 2: Maze",
    "Pacific Island-Bunker Plateau 1: Maze",
    "Pacific Island-Bunker Lighthouse 3: Room",
    "Pacific Island-Bunker Moai 1: Bridge",
    "Pacific Island-Bunker Lighthouse 1: Bridge",
    "Pacific Island-Bunker Moai 3: Room",
    "Pacific Island-Bunker Lighthouse 2: Tower"
]








Slipstream_Easy_Hailstorm_Skips = [
    "Antarctica-Midfield Beacon",
    "Deep Amazon-Island Altar",
    
]


Slipstream_Easy_Dash_Skips = [
    "Deep Amazon-Waterfall Rock"
]


Slipstream_Easy_Dash_or_Hailstorm_Skips = [
    "Deep Amazon-Spawn Ledge"
]


Slipstream_Easy_Dash_and_Highjump_Skips = [
    "Alaska-Cave's Far Ledge"
]





Slipstream_Easy_Skips = [
    "Amazon-Spire",
    "Antarctica-Lonely Island",
    "Deep Amazon-Patrolling Dropship",
    "Mid Atlantic-Distant Island",
    "Pacific Island-Moai",
    "Pacific Island-Back of the Volcano",
    "Pacific Island-Volcano Path",
    "Pacific Island-Stronghold Ledge",
    "Pacific Island-High Volcano Ledge",
    "Pacific Island-Above the Waterfall",
    "Pacific Island-Small Island",
    "Pacific Island-Bunker Moai 2: Maze",
    "Pacific Island-Bunker Moai 1: Bridge",
    "Pacific Island-Bunker Moai 3: Room",
    "Pacific Island Boss"
]


Highjump_Easy_Skips = [
    "Alaska-Mountaintop",
    "Alaska-Cave's Right Fork",
    "Alaska-Cave's Left Fork",
    "Alaska-Cave's Pool",
    "Alaska-Escape",
    "Starship-Start of the Climb",
    "Starship-First Steps",
    "Starship-Main Elevator",
    "Starship-Sideways Elevator",
    "Starship-Lower Dropship",
    "Starship-Bait",
    "Starship-Free Space",
    "Starship-Across the Gap",
    "Starship-Early Gift",
    "Starship-Bridge",
    "Starship-Top of the Crashed Ship",
    "Starship-Dropdown 1",
    "Starship-Risky Jump",
    "Starship-Middle Dropship",
    "Starship-Dropdown 2",
    "Starship-Rock 3",
    "Starship Boss",
    "Alaska Complete"
]









Slipstream_Hard_Dash_Skips = [
    "Amazon-Spire",
    "Alaska-Cave's Far Ledge",
    "Pacific Island-Volcano Path",
    "Pacific Island-High Volcano Ledge",
    "Pacific Island-Stronghold Ledge",
    "Pacific Island-Back of the Volcano",
    "Pacific Island Boss"
]


Slipstream_Hard_Dash_or_Flashbang_Skips = [
    "Antarctica-Midfield Beacon",
    "Deep Amazon-Spawn Ledge"
]


Slipstream_Hard_Hailstorm_Skips = [
    "Antarctica-Lonely Island"
]


Slipstream_Hard_Hailstorm_or_Dash_Skips = [
    "Deep Amazon-Waterfall Rock"
]


Slipstream_Hard_Flashbang_Skips = [
    "Deep Amazon-Island Altar"
]


Highjump_Hard_Slipstream_Skips = [
    "Starship-Start of the Climb",
    "Starship-First Steps",
    "Starship-Main Elevator",
    "Starship-Sideways Elevator",
    "Starship-Lower Dropship",
    "Starship-Bait",
    "Starship-Free Space",
    "Starship-Across the Gap",
    "Starship-Early Gift",
    "Starship-Bridge",
    "Starship-Top of the Crashed Ship",
    "Starship-Dropdown 1",
    "Starship-Risky Jump",
    "Starship-Middle Dropship",
    "Starship-Dropdown 2",
    "Starship-Rock 3",
    "Starship Boss"
]





Slipstream_Hard_Skips = [
    "Deep Amazon-Patrolling Dropship",
    "Mid Atlantic-Distant Island"
]


Explosive_Hard_Skips = [
    "Antarctica-Research Base Office 1",
    "Antarctica-Research Base Containers 1",
    "Antarctica-Research Base Containers 2",
    "Antarctica-Research Base Office 3",
    "Antarctica-Research Base Office 4",
    "Antarctica-Research Base Office 2",
    "Pacific Island-Small Silo",
    "Pacific Island-Large Silo"
]