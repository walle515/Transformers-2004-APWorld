from . import database
from BaseClasses import ItemClassification
from worlds.Files import APPatch
import zipfile
import os



class Transformers04Patch(APPatch):
    game = "Transformers (2004)"
    patch_file_ending = ".aptf"
    contents = ""
    filename = ""
    
    def write_contents(self, opened_zipfile: zipfile.ZipFile) -> None:
        super().write_contents(opened_zipfile)
        
        opened_zipfile.writestr(
            self.filename,
            self.contents
        )



def generate_patch(self, world, output_directory):
    # get world file name
    file_name = world.multiworld.get_out_file_name_base(world.player)
    
    # load visible progression option and generate Exodus Seed
    visible_progression = world.options.visible_progression_items
    random_number_seed = world.random.randint(0,65535)
    
    # Setup the Exodus File Header with output style version number and Exodus settings
    contents = ""
    contents += "Archipelago \r\n"
    contents += "1 \r\n"
    contents += str(int(self.options.randomize_stats)) + " "
    contents += str(int(self.options.randomize_mini_power)) + " "
    contents += str(int(self.options.balance_minicon_levels)) + " "
    contents += str(int(self.options.randomize_mini_color)) + " "
    contents += str(int(self.options.balance_minicon_colors)) + " "
    contents += "\r\n"
    contents += str(int(self.options.minicon_count)) + " \r\n"
    contents += str(random_num) + " \r\n"
    
    
    # Get location/item data for locations in our own game
    data = {
        location.name: location.item
        for location in world.multiworld.get_filled_locations(self.player)
    }
    
    
    
    # Loop through locations/items and handle locations as they show up
    for location, item in data.items():
        #location ID
        loc_id = database.get_id(location)
        item_id = database.get_id(item.name)
        
        #if location is a boss location, skip
        if (loc_id >= 9000 and loc_id <= 9010):
            continue
        
        
        
        # if the location is a bunker, then check if it is actually a datacon for this game, and if not,
        #   then make it an archipelago datacon
        if location in database.Bunker_Locations:
            if (item.player == world.player) and item_id >= 50 and item_id < 150:
                item_id -= 50
            else
                item_id = database.Archipelago_Datacon_ID
            # Write to contents and loop back
            contents += str(0) + " " + str(loc_id) + " " + str(item_id) + " \r\n"
        
        
        
        # if not a bunker but Visible Progression is on, then set locations to be minicon or datacon by progression
        # (since minicons are progression and datacons are filler, then those are always "visible progression")
        elif visible_progression:
            # if the item belongs to the player, then adjust the item_id as needed
            if item.player == world.player:
                # if its a minicon, adjust ID and set the bool to true
                if item_id > 0 and item_id < 50:
                    minicon_bool = 1
                    item_id += 3
                # if its a datacon, set bool to false and adjust ID
                if item_id >= 50 and item_id < 150:
                    minicon_bool = 0
                    item_id -= 50
                # if its anything else, adjust by classification
                if item_id >= 150:
                    if ((item.classification & ItemClassification.progression) or (item.classification & ItemClassification.trap)):
                        minicon_bool = 1
                        item_id = database.Archipelago_Minicon_ID
                    else:
                        minicon_bool = 0
                        item_id = database.Archipelago_Datacon_ID
            # If the item does not belong to the player, then adjust by classification.
            else:
                if ((item.classification & ItemClassification.progression) or (item.classification & ItemClassification.trap)):
                    minicon_bool = 1
                    item_id = database.Archipelago_Minicon_ID
                else:
                    minicon_bool = 0
                    item_id = database.Archipelago_Datacon_ID
            # Write to contents and loop back
            contents += str(minicon_bool) + " " + str(loc_id) + " " + str(item_id) + " \r\n"
        
        
        
        
        # if visible progression is off and its not a bunker, then minicons and datacons from this game are normal,
        #   but any other item for this game is an archipelago minicon (other than bunkers) and any item for
        #   another game is an archipelago datacon. This forces players to check datacons.
        else:
            if item.player == world.player:
                minicon_bool = 1
                if item_id < 50:
                    item_id += 3
                elif item_id >= 50 and item_id < 150:
                    minicon_bool = 0
                    item_id -= 50
                else:
                    item_id = database.Archipelago_Minicon_ID
            else:
                item_id = database.Archipelago_Datacon_ID
                minicon_bool = 0
            # write contents and loop back
            contents += str(minicon_bool) + " " + str(loc_id) + " " + str(item_id) + " \r\n"
    
    # End of for loop
    
    
    
    
    # Create patch file containing manifest and Exodus.txt where contents is written
    patch_path = os.path.join(output_directory, file_name + ".aptf")
    patch = Transformers04Patch(
        player = world.player,
        player_name = world.player_name
    )
    patch.filename = "Exodus.txt"
    patch.contents = contents
    patch.write(patch_path)