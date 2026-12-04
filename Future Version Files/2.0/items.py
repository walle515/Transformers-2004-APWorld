from __future__ import annotations
from typing import TYPE_CHECKING

from BaseClasses import Item, ItemClassification

from . import database

if TYPE_CHECKING:
    from .world import Transformers04World



class Transformers04Item(Item):
    game = "Transformers (2004)"




# Returns an item name for either a trap or a filler item (not a datacon)
def get_random_filler_item_name(world: Transformers04World) -> str:
    # if a random number 0-99 is less than the trap percent, then the filler item is a trap
    if world.random.randint(0,99) < world.options.trap_chance:
        # make array of trap item names
        traps = [
            item.name
            for item in database.ITEMS
            if item.classification == ItemClassification.trap
        ]
        # return a random trap name from the array
        return traps[world.random.randint(0, len(traps)-1)]
        
    # if not a trap, then produce a filler item that is not a datacon
    else:
        # make array of filler item names
        filler = [
            item.name
            for item in database.ITEMS
            if item.classification == ItemClassification.filler and not item.name.startswith("Datacon")
        ]
        # return a random filler name from the array
        return filler[world.random.randint(0, len(filler)-1)]




# creates item pool for the game
def create_all_items(world: Transformers04World):
    
    # Check if any level unlocks are in the start inventory
    start_inventory = world.options.start_inventory.values
    start_inventory_levels = [False for _ in range(len(database.Level_Unlocks))]
    start_level_detected = False
    levels = 0
    for x in range(len(database.Level_Unlocks)):
        if start_inventory.get(database.Level_Unlocks[x], 0) > 0:
            world.log.info(f"Starting Inventory Level Detected: {database.Level_Name[x]}")
            start_inventory_levels[x] = True
            start_level_detected = True
        levels += 1
    
    # Create a random number for later
    random_num = world.random.randint(0,6)
    
    

    
    
    # Create Item Pool
    itempool: list[Item] = [
        world.create_item(item.name)
        for item in database.ITEMS
        if world.options.start_inventory.get(item.name, 0) == 0 and item.id < 150
    ]
    
    
    # Add level unlocks to the item pool based on options
    if world.options.randomize_levels:
        if not world.options.add_boss_locations:
            if start_level_detected:
                unlocks = database.Level_Unlocks
                for x in range(len(database.Level_Unlocks)):
                    if world.options.start_inventory.get(database.Level_Unlocks[x], 0) > 0:
                        unlocks.remove(database.Level_Unlocks[x])
                if len(unlocks) < len(database.Boss_Locations):
                    for _ in range(len(database.Boss_Locations)-len(unlocks)):
                        unlocks.append(world.create_filler())
                while any(
                
                ):
                    world.random.shuffle(unlocks)
                boss_loc = {
                    loc: unlock
                    for loc, unlock in zip(unlocks, database.Boss_Locations)
                }