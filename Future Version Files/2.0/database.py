from BaseClasses import ItemClassification
from enum import IntEnum



Archipelago_Minicon_ID = 16     # 13 then plus 3
Archipelago_Datacon_ID = 15     # 65 minus 50



game_codes = [
    "SLUS-20668",
    
]



#Item Class
class ITEM:
    name: str
    id: int
    classification: int
    
    def __init__ (self, name, id, classification):
        self.name = name
        self.id = id
        self.classification = classification

ITEMS = [
    # Minicons
    ITEM("Skirmish", 2, ItemClassification.progression),
    ITEM("Firefight", 3, ItemClassification.progression),
    ITEM("Aftershock", 4, ItemClassification.progression),
    ITEM("Sparkjump", 5, ItemClassification.progression),
    ITEM("Jumpstart", 6, ItemClassification.progression),
    ITEM("Overwatch", 7, ItemClassification.progression),
    ITEM("Aurora", 8, ItemClassification.progression),
    ITEM("Corona", 9, ItemClassification.progression),
    ITEM("Flashbang", 11, ItemClassification.progression),
    ITEM("Hailstorm", 12, ItemClassification.progression),
    ITEM("Knockdown", 15, ItemClassification.progression),
    ITEM("Airburst", 16, ItemClassification.progression),
    ITEM("Slapshot", 17, ItemClassification.progression),
    ITEM("Lock-on", 18, ItemClassification.progression),
    ITEM("Watchdog", 19, ItemClassification.progression),
    ITEM("Claymore", 20, ItemClassification.progression),
    ITEM("Lookout", 21, ItemClassification.progression),
    ITEM("Twister", 22, ItemClassification.progression),
    ITEM("Shockpunch", 24, ItemClassification.progression),
    ITEM("Slipstream", 25, ItemClassification.progression),
    ITEM("Discord", 27, ItemClassification.progression),
    ITEM("Safeguard", 28, ItemClassification.progression),
    ITEM("Bulletproof", 29, ItemClassification.progression),
    ITEM("Stronghold", 30, ItemClassification.progression),
    ITEM("Highgear", 31, ItemClassification.progression),
    ITEM("Smackdown", 33, ItemClassification.progression),
    ITEM("Shieldwall", 34, ItemClassification.progression),
    ITEM("Hawkeye", 35, ItemClassification.progression),
    ITEM("Deflector", 36, ItemClassification.progression),
    ITEM("Fullspeed", 37, ItemClassification.progression),
    ITEM("Pressurepoint", 38, ItemClassification.progression),
    ITEM("Shepherd", 39, ItemClassification.progression),
    ITEM("Rangefinder", 40, ItemClassification.progression),
    ITEM("Kickback", 41, ItemClassification.progression),
    ITEM("Covert", 42, ItemClassification.progression),
    ITEM("Tractor", 43, ItemClassification.progression),
    ITEM("Buildup", 45, ItemClassification.progression),
    ITEM("Comeback", 46, ItemClassification.progression),
    ITEM("Highjump", 47, ItemClassification.progression),
    ITEM("Failsafe", 48, ItemClassification.progression),
    
    
    #Datacons (subtract 50 for actual ID)
    ITEM("Datacon (CharacterEnergon)", 51, ItemClassification.filler),
    ITEM("Datacon (RendersAutobots2)", 52, ItemClassification.filler),
    ITEM("Datacon (CardArtwork)", 53, ItemClassification.filler),
    ITEM("Datacon (DecepticloneSubmission)", 54, ItemClassification.filler),
    ITEM("Datacon (LeClezio1)", 55, ItemClassification.filler),
    ITEM("Datacon (RendersDecepticons2)", 56, ItemClassification.filler),
    ITEM("Datacon (ConceptArtDecepticlone)", 57, ItemClassification.filler),
    ITEM("Datacon (LeClezio2)", 58, ItemClassification.filler),
    ITEM("Datacon (TVSeriesThemeMusic)", 59, ItemClassification.filler),
    ITEM("Datacon (LevelStoryboardsAmazon)", 60, ItemClassification.filler),
    ITEM("Datacon (ArtPostcards)", 61, ItemClassification.filler),
    ITEM("Datacon (InstructionSheetOptimus)", 62, ItemClassification.filler),
    ITEM("Datacon (ConceptArtAutobots)", 63, ItemClassification.filler),
    ITEM("Datacon (MovieStills6)", 64, ItemClassification.filler),
    ITEM("Datacon (RendersDecepticon)", 66, ItemClassification.filler),
    ITEM("Datacon (ThemeRegurgitator)", 67, ItemClassification.filler),
    ITEM("Datacon (MiniComic1)", 68, ItemClassification.filler),
    ITEM("Datacon (MiniComic2)", 69, ItemClassification.filler),
    ITEM("Datacon (MiniComic3)", 70, ItemClassification.filler),
    ITEM("Datacon (MiniComic4)", 71, ItemClassification.filler),
    ITEM("Datacon (ProductionArtAmazon)", 72, ItemClassification.filler),
    ITEM("Datacon (ProductionArtAntarctica)", 73, ItemClassification.filler),
    ITEM("Datacon (ProductionArtDeepAmazon)", 74, ItemClassification.filler),
    ITEM("Datacon (ProductionArtMidAtlantic)", 75, ItemClassification.filler),
    ITEM("Datacon (ProductionArtAlaska)", 76, ItemClassification.filler),
    ITEM("Datacon (ProductionArtStarship)", 77, ItemClassification.filler),
    ITEM("Datacon (ProdcutionArtPacificIsland)", 78, ItemClassification.filler),
    ITEM("Datacon (ProductionArtAutobotHQ)", 79, ItemClassification.filler),
    ITEM("Datacon (RendersAutobots)", 80, ItemClassification.filler),
    ITEM("Datacon (RendersDecepticlone)", 81, ItemClassification.filler),
    ITEM("Datacon (RendersMiniCons)", 82, ItemClassification.filler),
    ITEM("Datacon (ToyProductionHotShot)", 83, ItemClassification.filler),
    ITEM("Datacon (ToyProductionOptimus)", 84, ItemClassification.filler),
    ITEM("Datacon (ToyProductionRedAlert)", 85, ItemClassification.filler),
    ITEM("Datacon (ToyProductionMinicons)", 86, ItemClassification.filler),
    ITEM("Datacon (ToyProductionCyclonus)", 87, ItemClassification.filler),
    ITEM("Datacon (ToyProductionStarscream)", 88, ItemClassification.filler),
    ITEM("Datacon (ToyProductionTidalWave)", 89, ItemClassification.filler),
    ITEM("Datacon (ToyProductionMegatron)", 90, ItemClassification.filler),
    ITEM("Datacon (RendersAutobots3)", 91, ItemClassification.filler),
    ITEM("Datacon (CGProductionSequence2)", 92, ItemClassification.filler),
    ITEM("Datacon (CGProductionSequence)", 93, ItemClassification.filler),
    ITEM("Datacon (InstructionSheetMegatron)", 94, ItemClassification.filler),
    ITEM("Datacon (InstructionSheetHotShot)", 95, ItemClassification.filler),
    ITEM("Datacon (RendersDecepticlone2)", 96, ItemClassification.filler),
    ITEM("Datacon (RendersDecepticlone3)", 97, ItemClassification.filler),
    ITEM("Datacon (RendersDecepticlone4)", 98, ItemClassification.filler),
    ITEM("Datacon (TVSpot1)", 99, ItemClassification.filler),
    ITEM("Datacon (TVSpot2)", 100, ItemClassification.filler),
    ITEM("Datacon (TVSpot3)", 101, ItemClassification.filler),
    ITEM("Datacon (TVSpot4)", 102, ItemClassification.filler),
    ITEM("Datacon (TVSpot5)", 103, ItemClassification.filler),
    ITEM("Datacon (InstructionSheetRedAlert)", 104, ItemClassification.filler),
    ITEM("Datacon (MovieStills1)", 105, ItemClassification.filler),
    ITEM("Datacon (MovieStills2)", 106, ItemClassification.filler),
    ITEM("Datacon (MovieStills3)", 107, ItemClassification.filler),
    ITEM("Datacon (MovieStills4)", 108, ItemClassification.filler),
    ITEM("Datacon (MovieStills5)", 109, ItemClassification.filler),
    ITEM("Datacon (Dropbox_Wishbone)", 110, ItemClassification.filler),
    ITEM("Datacon (ThemeDropbox)", 111, ItemClassification.filler),
    ITEM("Datacon (LaunchPhotos)", 112, ItemClassification.filler),
    ITEM("Datacon (ThemeOrchestral)", 113, ItemClassification.filler),
    
    
    #Custom Items
    ITEM("Health Refill", 151, ItemClassification.filler),
    ITEM("Big Head (Next Level)", 152, ItemClassification.filler),
    ITEM("Stealth Trap", 153, ItemClassification.trap),
    ITEM("Freeze Trap", 154, ItemClassification.trap),
    
    
    #Level Unlocks (subtrack 160 for level ID)
    ITEM(Level_Name[0] + " Level Unlock", 160, ItemClassification.progression),
    ITEM(Level_Name[1] + " Level Unlock", 161, ItemClassification.progression),
    ITEM(Level_Name[2] + " Level Unlock", 162, ItemClassification.progression),
    ITEM(Level_Name[3] + " Level Unlock", 163, ItemClassification.progression),
    ITEM(Level_Name[4] + " Level Unlock", 164, ItemClassification.progression),
    ITEM(Level_Name[5] + " Level Unlock", 165, ItemClassification.progression),
    ITEM(Level_Name[6] + " Level Unlock", 166, ItemClassification.progression),
    ITEM(Level_Name[7] + " Level Unlock", 167, ItemClassification.progression),
    
    # Progressive Level Unlock for non-random levels
    ITEM("Progressive Level Unlock", 168, ItemClassification.progression)
]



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



Level_ID = {name: id for id, name in Level_Name.items()}




class Logic(IntEnum):
    none = 0
    slipstream = 1
    highjump = 2
    slip_or_high = 3            #slipstream or highjump
    slip_and_high = 4           #slipstream and highjump
    explosive = 5               #any explosive
    explosive_and_slip = 6      #explosive and slipstream
    dash_or_slip = 7            #dash or slipstream
    damage_boost = 8            #flashbang or hailstorm
    slip_or_hail = 9            #slipstream or hailstorm
    slip_or_damage = 10         #slipstream or damage boost
    slip_dash_damage = 11       #slipstream or dash or flashbang or hailstorm
    high_dash_or_slip = 12      #(highjump and dash) or slipstream
    slip_dash_hail = 13         #dash or hailstorm or slipstream
    dash_high_slip = 14         #dash and highjump and slipstream
    slip_range_look = 15        #slipstream and (rangefinder or lookout)
    




class LOCATION:
    name: str
    id: int
    level: str
    Default_Logic: Logic
    Easy_Skip_Logic: Logic
    Hard_Skip_Logic: Logic
    
    def __init__(self, name, id, level, default, easy, hard):
        self.name = name
        self.id = id
        self.level = level
        self.Default_Logic = default
        self.Easy_Skip_Logic = easy
        self.Hard_Skip_Logic = hard



#Location name, ID, Level Name, Default Logic, Easy Skip Logic, Hard Skip Logic
LOCATIONS = [
    #Amazon
    LOCATION("Amazon-Claymore Cave", 1, Level_Name[0], Logic.none, Logic.none, Logic.none),
    LOCATION("Amazon-Spire", 2, Level_Name[0], Logic.slipstream, Logic.slipstream, Logic.dash_or_slip),
    LOCATION("Amazon-Neighboring Mountain", 3, Level_Name[0], Logic.slipstream, Logic.none, Logic.none),
    LOCATION("Amazon-Ravine Cliff Cave", 4, Level_Name[0], Logic.slipstream, Logic.none, Logic.none),
    LOCATION("Amazon-Pressurepoint's Corner", 5, Level_Name[0], Logic.none, Logic.none, Logic.none),
    LOCATION("Amazon-Foot of the Mountain", 6, Level_Name[0], Logic.none, Logic.none, Logic.none),
    LOCATION("Amazon-Mountain Ruins", 7, Level_Name[0], Logic.none, Logic.none, Logic.none),
    LOCATION("Amazon-Before the Waterfall Bridge", 8, Level_Name[0], Logic.none, Logic.none, Logic.none),
    LOCATION("Amazon-Spidertank Triplets", 9, Level_Name[0], Logic.slip_or_high, Logic.none, Logic.none),
    LOCATION("Amazon-Ruined Temple Alcove", 10, Level_Name[0], Logic.none, Logic.none, Logic.none),
    LOCATION("Amazon-Forest before the Bridge", 11, Level_Name[0], Logic.none, Logic.none, Logic.none),
    LOCATION("Amazon-Ruined Temple Ledge", 12, Level_Name[0], Logic.none, Logic.none, Logic.none),
    LOCATION("Amazon-Forest before Firefight", 13, Level_Name[0], Logic.none, Logic.none, Logic.none),
    LOCATION("Amazon-Tutorial Minicon", 14, Level_Name[0], Logic.none, Logic.none, Logic.none),
    LOCATION("Amazon-Ruined Temple Courtyard", 15, Level_Name[0], Logic.none, Logic.none, Logic.none),
    LOCATION("Amazon-Light Unit Party", 16, Level_Name[0], Logic.none, Logic.none, Logic.none),
    LOCATION("Amazon-Hidden Cave", 17, Level_Name[0], Logic.none, Logic.none, Logic.none),
    LOCATION("Amazon-Riverside Ledge", 18, Level_Name[0], Logic.none, Logic.none, Logic.none),
    LOCATION("Amazon-Waterfall Base", 19, Level_Name[0], Logic.none, Logic.none, Logic.none),
    LOCATION("Amazon-Forest after the Bridge", 20, Level_Name[0], Logic.none, Logic.none, Logic.none),
    LOCATION("Amazon-Surprise", 21, Level_Name[0], Logic.slipstream, Logic.none, Logic.none),
    LOCATION("Amazon-Forgettable Location", 22, Level_Name[0], Logic.slipstream, Logic.none, Logic.none),
    LOCATION("Amazon-Medium Unit Party", 23, Level_Name[0], Logic.slipstream, Logic.none, Logic.none),
    LOCATION("Amazon-Forest Across from the Basin 1", 24, Level_Name[0], Logic.slipstream, Logic.none, Logic.none),
    LOCATION("Amazon-Forest Across from the Basin 2", 25, Level_Name[0], Logic.slipstream, Logic.none, Logic.none),
    
    #Antarctica
    LOCATION("Antarctica-Rock of Power", 1026, Level_Name[1], Logic.highjump, Logic.none, Logic.none),
    LOCATION("Antarctica-Research Base Office 1", 1027, Level_Name[1], Logic.explosive, Logic.explosive, Logic.explosive),
    LOCATION("Antarctica-Midfield Beacon", 1028, Level_Name[1], Logic.slipstream, Logic.slip_or_hail, Logic.slip_dash_damage),
    LOCATION("Antarctica-Hide-and-Seek Champion", 1029, Level_Name[1], Logic.none, Logic.none, Logic.none),
    LOCATION("Antarctica-Research Base Containers 1", 1030, Level_Name[1], Logic.explosive, Logic.explosive, Logic.explosive),
    LOCATION("Antarctica-Research Base Containers 2", 1031, Level_Name[1], Logic.explosive, Logic.explosive, Logic.explosive),
    LOCATION("Antarctica-Research Base Office 3", 1032, Level_Name[1], Logic.explosive, Logic.explosive, Logic.explosive),
    LOCATION("Antarctica-Crashed Icebreaker", 1033, Level_Name[1], Logic.none, Logic.none, Logic.none),
    LOCATION("Antarctica-Research Center Hangar", 1034, Level_Name[1], Logic.none, Logic.none, Logic.none),
    LOCATION("Antarctica-Beachfront Property", 1035, Level_Name[1], Logic.none, Logic.none, Logic.none),
    LOCATION("Antarctica-Crashed Plane", 1036, Level_Name[1], Logic.none, Logic.none, Logic.none),
    LOCATION("Antarctica-Research Base Office 4", 1037, Level_Name[1], Logic.explosive, Logic.explosive, Logic.explosive),
    LOCATION("Antarctica-Crevasse Field Overlook", 1038, Level_Name[1], Logic.none, Logic.none, Logic.none),
    LOCATION("Antarctica-Lonely Island", 1039, Level_Name[1], Logic.slipstream, Logic.slipstream, Logic.slip_or_hail),
    LOCATION("Antarctica-Research Base Office 2", 1040, Level_Name[1], Logic.explosive, Logic.explosive, Logic.explosive),
    LOCATION("Antarctica-Across the Field", 1041, Level_Name[1], Logic.none, Logic.none, Logic.none),
    
    #Deep Amazon
    LOCATION("Deep Amazon-Island Altar", 2042, Level_Name[2], Logic.slipstream, Logic.slip_or_hail, Logic.slip_or_damage),
    LOCATION("Deep Amazon-Top of the Temple", 2043, Level_Name[2], Logic.none, Logic.none, Logic.none),
    LOCATION("Deep Amazon-Spawn Ledge", 2044, Level_Name[2], Logic.slipstream, Logic.slip_dash_hail, Logic.slip_dash_damage),
    LOCATION("Deep Amazon-Waterfall Rock", 2045, Level_Name[2], Logic.slipstream, Logic.dash_or_slip, Logic.slip_dash_hail),
    LOCATION("Deep Amazon-Jungle Ruins", 2046, Level_Name[2], Logic.none, Logic.none, Logic.none),
    LOCATION("Deep Amazon-Patrolling Dropship", 2047, Level_Name[2], Logic.slipstream, Logic.slipstream, Logic.slipstream),
    LOCATION("Deep Amazon-Jungle Village Outskirts", 2048, Level_Name[2], Logic.none, Logic.none, Logic.none),
    LOCATION("Deep Amazon-Field before the Bridge", 2049, Level_Name[2], Logic.none, Logic.none, Logic.none),
    LOCATION("Deep Amazon-Temple Climb", 2050, Level_Name[2], Logic.none, Logic.none, Logic.none),
    LOCATION("Deep Amazon-Mid-Jungle Ditch", 2051, Level_Name[2], Logic.none, Logic.none, Logic.none),
    LOCATION("Deep Amazon-Village at the Foot of the Hill", 2052, Level_Name[2], Logic.none, Logic.none, Logic.none),
    LOCATION("Deep Amazon-Jungle Village Warpgate", 2053, Level_Name[2], Logic.none, Logic.none, Logic.none),
    LOCATION("Deep Amazon-Temple Dead End", 2054, Level_Name[2], Logic.none, Logic.none, Logic.none),
    LOCATION("Deep Amazon-Temple Pool", 2055, Level_Name[2], Logic.highjump, Logic.none, Logic.none),
    LOCATION("Deep Amazon-Antechamber Alcove", 2056, Level_Name[2], Logic.highjump, Logic.none, Logic.none),
    LOCATION("Deep Amazon-Forest before the Bridge", 2057, Level_Name[2], Logic.none, Logic.none, Logic.none),
    LOCATION("Deep Amazon-Antechamber", 2058, Level_Name[2], Logic.none, Logic.none, Logic.none),
    LOCATION("Deep Amazon-Temple Side-Path", 2059, Level_Name[2], Logic.none, Logic.none, Logic.none),
    LOCATION("Deep Amazon-Behind the Temple", 2060, Level_Name[2], Logic.none, Logic.none, Logic.none),
    
    #Mid Atlantic
    LOCATION("Mid Atlantic-Vanilla Progression", 3061, Level_Name[3], Logic.none, Logic.none, Logic.none),
    LOCATION("Mid Atlantic-Distant Island", 3062, Level_Name[3], Logic.slipstream, Logic.slipstream, Logic.slipstream),
    LOCATION("Mid Atlantic-Pinnacle Rock", 3063, Level_Name[3], Logic.none, Logic.none, Logic.none),
    LOCATION("Mid Atlantic-Atoll", 3064, Level_Name[3], Logic.none, Logic.none, Logic.none),
    
    #Alaska
    LOCATION("Alaska-Mountaintop", 4069, Level_Name[4], Logic.highjump, Logic.highjump, Logic.none),
    LOCATION("Alaska-Small Forest", 4070, Level_Name[4], Logic.none, Logic.none, Logic.none),
    LOCATION("Alaska-Cave's Far Ledge", 4071, Level_Name[4], Logic.slip_and_high, Logic.high_dash_or_slip, Logic.dash_or_slip),
    LOCATION("Alaska-Cave's Right Fork", 4072, Level_Name[4], Logic.highjump, Logic.highjump, Logic.none),
    LOCATION("Alaska-Cave's Left Fork", 4073, Level_Name[4], Logic.highjump, Logic.highjump, Logic.none),
    LOCATION("Alaska-Cave's Pool", 4074, Level_Name[4], Logic.highjump, Logic.highjump, Logic.none),
    LOCATION("Alaska-Along the Canyon", 4075, Level_Name[4], Logic.none, Logic.none, Logic.none),
    LOCATION("Alaska-Ocean Overlook", 4076, Level_Name[4], Logic.none, Logic.none, Logic.none),
    LOCATION("Alaska-Hidden Hill", 4077, Level_Name[4], Logic.none, Logic.none, Logic.none),
    LOCATION("Alaska-Canyon Clearing Ledge 1", 4078, Level_Name[4], Logic.none, Logic.none, Logic.none),
    LOCATION("Alaska-Battlefield", 4079, Level_Name[4], Logic.none, Logic.none, Logic.none),
    LOCATION("Alaska-Canyon Clearing Ledge 2", 4080, Level_Name[4], Logic.none, Logic.none, Logic.none),
    LOCATION("Alaska-Dropship Island", 4081, Level_Name[4], Logic.slipstream, Logic.none, Logic.none),
    LOCATION("Alaska-Peninsula", 4082, Level_Name[4], Logic.none, Logic.none, Logic.none),
    LOCATION("Alaska-Escape", 4083, Level_Name[4], Logic.highjump, Logic.highjump, Logic.none),
    LOCATION("Alaska-Hillside", 4084, Level_Name[4], Logic.none, Logic.none, Logic.none),
    
    #Starship
    LOCATION("Starship-Start of the Climb", 5085, Level_Name[5], Logic.highjump, Logic.highjump, Logic.slip_or_high),
    LOCATION("Starship-First Steps", 5086, Level_Name[5], Logic.highjump, Logic.highjump, Logic.slip_or_high),
    LOCATION("Starship-Main Elevator", 5087, Level_Name[5], Logic.highjump, Logic.highjump, Logic.slip_or_high),
    LOCATION("Starship-Sideways Elevator", 5088, Level_Name[5], Logic.highjump, Logic.highjump, Logic.slip_or_high),
    LOCATION("Starship-Lower Dropship", 5089, Level_Name[5], Logic.highjump, Logic.highjump, Logic.slip_or_high),
    LOCATION("Starship-Bait", 5090, Level_Name[5], Logic.highjump, Logic.highjump, Logic.slip_or_high),
    LOCATION("Starship-Free Space", 5091, Level_Name[5]),
    LOCATION("Starship-Across the Gap", 5092, Level_Name[5], Logic.highjump, Logic.highjump, Logic.slip_or_high),
    LOCATION("Starship-Early Gift", 5093, Level_Name[5], Logic.highjump, Logic.highjump, Logic.slip_or_high),
    LOCATION("Starship-Bridge", 5094, Level_Name[5], Logic.highjump, Logic.highjump, Logic.slip_or_high),
    LOCATION("Starship-Top of the Crashed Ship", 5096, Level_Name[5], Logic.highjump, Logic.highjump, Logic.slip_or_high),
    LOCATION("Starship-Dropdown 1", 5097, Level_Name[5], Logic.highjump, Logic.highjump, Logic.slip_or_high),
    LOCATION("Starship-Risky Jump", 5098, Level_Name[5], Logic.highjump, Logic.highjump, Logic.slip_or_high),
    LOCATION("Starship-Rock 1", 5099, Level_Name[5], Logic.dash_high_slip, Logic.dash_high_slip, Logic.slipstream),
    LOCATION("Starship-Middle Dropship", 5100, Level_Name[5], Logic.highjump, Logic.highjump, Logic.slip_or_high),
    LOCATION("Starship-Dropdown 2", 5101, Level_Name[5], Logic.highjump, Logic.highjump, Logic.slip_or_high),
    LOCATION("Starship-Rock 2", 5102, Level_Name[5], Logic.dash_high_slip, Logic.dash_high_slip, Logic.slipstream),
    LOCATION("Starship-Rock 3", 5103, Level_Name[5], Logic.highjump, Logic.highjump, Logic.slip_or_high),
    LOCATION("Starship-Rock 4", 5104, Level_Name[5], Logic.dash_high_slip, Logic.dash_high_slip, Logic.slipstream),
    
    #Pacific Island
    LOCATION("Pacific Island-Small Silo", 6105, Level_Name[6], Logic.explosive_and_slip, Logic.explosive_and_slip, Logic.explosive),
    LOCATION("Pacific Island-Moai", 6106, Level_Name[6], Logic.slipstream, Logic.slipstream, Logic.none),
    LOCATION("Pacific Island-Back of the Volcano", 6107, Level_Name[6], Logic.slipstream, Logic.slipstream, Logic.dash_or_slip),
    LOCATION("Pacific Island-Volcano Path", 6108, Level_Name[6], Logic.slipstream, Logic.slipstream, Logic.dash_or_slip),
    LOCATION("Pacific Island-Lighthouse", 6109, Level_Name[6], Logic.slipstream, Logic.none, Logic.none),
    LOCATION("Pacific Island-Waterfall Climb", 6110, Level_Name[6], Logic.slipstream, Logic.none, Logic.none),
    LOCATION("Pacific Island-Stronghold Ledge", 6111, Level_Name[6], Logic.slipstream, Logic.slipstream, Logic.dash_or_slip),
    LOCATION("Pacific Island-High Volcano Ledge", 6112, Level_Name[6], Logic.slipstream, Logic.slipstream, Logic.dash_or_slip),
    LOCATION("Pacific Island-Forest Basin", 6113, Level_Name[6], Logic.none, Logic.none, Logic.none),
    LOCATION("Pacific Island-Hidden Ledge", 6114, Level_Name[6], Logic.slipstream, Logic.none, Logic.none),
    LOCATION("Pacific Island-Above the Waterfall", 6115, Level_Name[6], Logic.slipstream, Logic.slipstream, Logic.none),
    LOCATION("Pacific Island-Large Silo", 6116, Level_Name[6], Logic.explosive_and_slip, Logic.explosive_and_slip, Logic.explosive),
    LOCATION("Pacific Island-Small Island", 6117, Level_Name[6], Logic.slipstream, Logic.slipstream, Logic.none),
    LOCATION("Pacific Island-Bunker Plateau 2, Room", 6118, Level_Name[6], Logic.slipstream, Logic.none, Logic.none),
    LOCATION("Pacific Island-Bunker Plateau 3, Tower", 6119, Level_Name[6], Logic.slipstream, Logic.none, Logic.none),
    LOCATION("Pacific Island-Bunker Moai 2, Maze", 6120, Level_Name[6], Logic.slipstream, Logic.slipstream, Logic.none),
    LOCATION("Pacific Island-Bunker Plateau 1, Maze", 6121, Level_Name[6], Logic.slipstream, Logic.none, Logic.none),
    LOCATION("Pacific Island-Bunker Lighthouse 3, Room", 6122, Level_Name[6], Logic.slipstream, Logic.none, Logic.none),
    LOCATION("Pacific Island-Bunker Moai 1, Bridge", 6123, Level_Name[6], Logic.slipstream, Logic.slipstream, Logic.none),
    LOCATION("Pacific Island-Bunker Lighthouse 1, Bridge", 6124, Level_Name[6], Logic.slipstream, Logic.none, Logic.none),
    LOCATION("Pacific Island-Bunker Moai 3, Room", 6125, Level_Name[6], Logic.slipstream, Logic.slipstream, Logic.none),
    LOCATION("Pacific Island-Bunker Lighthouse 2, Tower", 6126, Level_Name[6], Logic.slipstream, Logic.none, Logic.none),
    
    #Extra Beginner Location
    LOCATION("Beginner Location", 999, "Menu", Logic.none, Logic.none, Logic.none),
    
    #Boss Locations
    LOCATION("Amazon Boss", 9001, Level_Name[0], Logic.none, Logic.none, Logic.none),
    LOCATION("Antarctica Boss", 9002, Level_Name[1], Logic.none, Logic.none, Logic.none),
    LOCATION("Deep Amazon Boss", 9003, Level_Name[2], Logic.none, Logic.none, Logic.none),
    LOCATION("Mid Atlantic Boss", 9004, Level_Name[3], Logic.slip_range_look, Logic.slip_range_look, Logic.slipstream),
    LOCATION("Alaska Complete", 9005, Level_Name[4], Logic.highjump, Logic.highjump, Logic.none),
    LOCATION("Starship Boss", 9006, Level_Name[5], Logic.highjump, Logic.highjump, Logic.slip_or_high),
    LOCATION("Pacific Island Boss", 9007, Level_Name[6], Logic.slipstream, Logic.slipstream, Logic.dash_or_slip)
]



def get_id(name:str) -> int:
    for item in ITEMS:
        if item.name == name:
            return item.id
    for location in LOCATIONS:
        if location.name == name:
            return location.id
    return -1



def get_classification(name:str) -> int:
    for item in ITEMS:
        if item.name == name:
            return item.classification
    return -1



def get_level(name:str) -> str:
    for location in LOCATIONS:
        if location.name == name:
            return location.level
    return "N/A"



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



#Original ID : Linked ID
Reverse_Linked_Locations = {
    3061 : 3065,
    3062 : 3066,
    3063 : 3068,
    3064 : 3067,
    5094 : 5095,
}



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



Datacons = [
    "Datacon (CharacterEnergon)",
    "Datacon (RendersAutobots2)",
    "Datacon (CardArtwork)",
    "Datacon (DecepticloneSubmission)",
    "Datacon (LeClezio1)",
    "Datacon (RendersDecepticons2)",
    "Datacon (ConceptArtDecepticlone)",
    "Datacon (LeClezio2)",
    "Datacon (TVSeriesThemeMusic)",
    "Datacon (LevelStoryboardsAmazon)",
    "Datacon (ArtPostcards)",
    "Datacon (InstructionSheetOptimus)",
    "Datacon (ConceptArtAutobots)",
    "Datacon (MovieStills6)",
    #"Datacon (MovieStills7)",
    "Datacon (RendersDecepticon)",
    "Datacon (ThemeRegurgitator)",
    "Datacon (MiniComic1)",
    "Datacon (MiniComic2)",
    "Datacon (MiniComic3)",
    "Datacon (MiniComic4)",
    "Datacon (ProductionArtAmazon)",
    "Datacon (ProductionArtAntarctica)",
    "Datacon (ProductionArtDeepAmazon)",
    "Datacon (ProductionArtMidAtlantic)",
    "Datacon (ProductionArtAlaska)",
    "Datacon (ProductionArtStarship)",
    "Datacon (ProdcutionArtPacificIsland)",
    "Datacon (ProductionArtAutobotHQ)",
    "Datacon (RendersAutobots)",
    "Datacon (RendersDecepticlone)",
    "Datacon (RendersMiniCons)",
    "Datacon (ToyProductionHotShot)",
    "Datacon (ToyProductionOptimus)",
    "Datacon (ToyProductionRedAlert)",
    "Datacon (ToyProductionMinicons)",
    "Datacon (ToyProductionCyclonus)",
    "Datacon (ToyProductionStarscream)",
    "Datacon (ToyProductionTidalWave)",
    "Datacon (ToyProductionMegatron)",
    "Datacon (RendersAutobots3)",
    "Datacon (CGProductionSequence2)",
    "Datacon (CGProductionSequence)",
    "Datacon (InstructionSheetMegatron)",
    "Datacon (InstructionSheetHotShot)",
    "Datacon (RendersDecepticlone2)",
    "Datacon (RendersDecepticlone3)",
    "Datacon (RendersDecepticlone4)",
    "Datacon (TVSpot1)",
    "Datacon (TVSpot2)",
    "Datacon (TVSpot3)",
    "Datacon (TVSpot4)",
    "Datacon (TVSpot5)",
    "Datacon (InstructionSheetRedAlert)",
    "Datacon (MovieStills1)",
    "Datacon (MovieStills2)",
    "Datacon (MovieStills3)",
    "Datacon (MovieStills4)",
    "Datacon (MovieStills5)",
    "Datacon (Dropbox_Wishbone)",
    "Datacon (ThemeDropbox)",
    "Datacon (LaunchPhotos)",
    "Datacon (ThemeOrchestral)"
]



Level_Unlocks = [
    "Amazon Level Unlock",
    "Antarctica Level Unlock",
    "Deep Amazon Level Unlock",
    "Mid Atlantic Level Unlock",
    "Alaska Level Unlock",
    "Starship Level Unlock",
    "Pacific Island Level Unlock",
    "Unicron Level Unlock"
]



Boss_Locations = [
    "Amazon Boss",
    "Antarctica Boss",
    "Deep Amazon Boss",
    "Mid Atlantic Boss",
    "Alaska Complete",
    "Starship Boss",
    "Pacific Island Boss"
]



Explosive_Minicons = [
    "Claymore",
    "Failsafe",
    "Flashbang",
    "Hailstorm",
    "Lock-on",
    "Watchdog",
    "Slapshot"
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



