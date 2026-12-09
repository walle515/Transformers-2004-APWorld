from collections.abc import Mapping
from typing import Any

from worlds.AutoWorld import World
import logging

from . import database, items, locations, patch, regions, rules, web_world
from . import options as tf04_options



# World Class
class Transformers04World(World):
    game = "Transformers (2004)"
    web = web_world.Transformers04WebWorld()
    
    options_dataclass = tf04_options.Transformers04Options
    options: tf04_options.Transformers04Options
    
    # Creating static dicts using static array of classes
    location_name_to_id = {location.name: location.id for location in database.LOCATIONS}
    item_name_to_id = {item.name: item.id for item in database.ITEMS}
    
    # Start Region
    origin_region_name = "Menu"
    
    #logger
    log = logging.getLogger()
    
    
    def generate_early(self):
        # generate level order here
    
    
    def create_regions(self):
        regions.create_and_connect_regions(self)
        locations.create_all_locations(self)
    
    def set_rules(self):
        rules.set_all_rules(self)
    
    def create_items(self):
        items.create_all_items(self)
    
    def create_item(self, name: str) -> items.Transformers04Item:
        return items.Transformers04Item(name, database.get_classification(name), database.get_id(name), self.player)
    
    def get_filler_item_name(self) -> str:
        return items.get_random_filler_item_name(self)
    
    def fill_slot_data(self) -> Mapping[str, Any]:
        slot_data = self.options.as_dict(
            "trap_chance", 
            "minicon_count", 
            "add_starting_location", 
            "goal_option", 
            "randomize_levels", 
            "randomize_stats",
            "randomize_mini_power",
            "balance_minicon_levels",
            "randomize_mini_color",
            "balance_minicon_colors",
            "visible_progression_items",
            "death_link",
            "debug_mode",
            "bunkers_not_progressive",
            "add_boss_locations"
        )
        slot_data["level_order"] = #Level order goes here
        return slot_data
    
    def generate_output(self, output_directory: str):
        patch.generate_patch(self, output_directory)