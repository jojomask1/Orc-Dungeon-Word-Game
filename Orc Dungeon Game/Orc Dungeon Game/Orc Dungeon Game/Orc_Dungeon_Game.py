import os
import json
import shutil
import pandas as pd
import random

from PythonApplication1 import trigger_gatehouse_boss_battle
from Final_Ending import trigger_ending
def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')
# ==== MAIN MENU SECTION ====
SAVES_DIR = "saves"
def create_new_game(game_name):
    #Creates a new game directory and initializes files
    if not os.path.exists(SAVES_DIR):
        os.makedirs(SAVES_DIR)

    save_path = os.path.join(SAVES_DIR, game_name)

    if os.path.exists(save_path):
        print(f"Game '{game_name}' already exists.")
        return False

    os.makedirs(save_path)

    # Copy or create initial files
    for filename in [r"C:\Users\jo\Desktop\Python\Excercises\Basic Dungeon Word Game\Orc Dungeon Game\Orc_Fortress_Player.xlsx",
                     r"C:\Users\jo\Desktop\Python\Excercises\Basic Dungeon Word Game\Orc Dungeon Game\Orc_Fortress_Rooms.xlsx",
                     r"C:\Users\jo\Desktop\Python\Excercises\Basic Dungeon Word Game\Orc Dungeon Game\Orc_Fortress_Player_Inventory.xlsx",
                     ]:
        shutil.copy(filename, save_path)
        
    initial_data = {
    "name": game_name,
    "location": "X0Y0",           # starting room
    "health": 100,
    "armour": None,
    "weapon": None
}
    with open(os.path.join(save_path, "SaveData.json"), "w") as f:
        json.dump(initial_data, f, indent=4)

    add_to_index(game_name)

    print(f"Created new game save: {game_name}")
# Load Previous Game Data
def load_player_data(game_name):
    """Loads the player data from the Excel save."""
    save_dir = os.path.join("saves", game_name)
    player_file = os.path.join(save_dir, "Orc_Fortress_Player.xlsx")

    df = pd.read_excel(player_file)

    data = {
        "name": df.loc[df["Attribute"] == "Name", "Value"].values[0],
        "location": df.loc[df["Attribute"] == "Location", "Value"].values[0],
        "health": int(df.loc[df["Attribute"] == "Health", "Value"].values[0]) if not pd.isna(df.loc[df["Attribute"] == "Health", "Value"].values[0]) else 100,
        "armour": df.loc[df["Attribute"] == "Armour", "Value"].values[0],
        "weapon": df.loc[df["Attribute"] == "Weapon", "Value"].values[0],
    }
    return data

def add_to_index(game_name):
    #Adds a new save entry to the save index
    index_file = os.path.join(SAVES_DIR, "saves_index.json")
    if os.path.exists(index_file):
        with open(index_file, "r") as f:
            saves = json.load(f)
    else:
        saves = []
    saves.append(game_name)
    with open(index_file, "w") as f:
        json.dump(saves, f, indent=4)

def list_saves():
    #List available saved games based on actual directories
    if not os.path.exists(SAVES_DIR):
        return []
    return [name for name in os.listdir(SAVES_DIR) if os.path.isdir(os.path.join(SAVES_DIR, name))]

def load_game(game_name):
    save_dir = os.path.join(SAVES_DIR, game_name)
    json_file = os.path.join(save_dir, "SaveData.json")

    excel_data = load_player_data(game_name)

    if os.path.exists(json_file):
        with open(json_file, "r") as f:
            json_data = json.load(f)
    else:
        json_data = {}

    # Merge both, Excel takes priority
    game_data = {**json_data, **excel_data}
    print(f"Loaded save for game: {game_name}")
    return game_data

def main_menu():
    """Main menu for the player, looping until valid input is received. Returns (game_name, save_data)."""
    while True:
        saves = list_saves()

        print("\n=== ORC DUNGEON GAME ===")
        if saves:
            print("\nAvailable Saves:\n-----------------")
            for i, s in enumerate(saves, 1):
                print(f"{i}. {s}")

            print("\nEnter the number of an existing save to load it, or type 'new' to create a new game.")
        else:
            print("\nNo saved games found. Type 'new' to create your first one.")

        choice = input("\nYour choice: ").strip().lower()

        if choice == "new":
            game_name = input("Enter a name for your new game: ").strip()
            create_new_game(game_name)
            save_data = load_game(game_name)
            return game_name, save_data

        elif choice.isdigit() and 1 <= int(choice) <= len(saves):
            game_name = saves[int(choice) - 1]
            save_data = load_game(game_name)
            return game_name, save_data

        else:
            print("\nInvalid choice. Please try again.")
            continue

# ==== ROOM LOOP ====
class Room:
    def __init__(self, name, description, items, furniture, creatures, exits):
        self.name = name
        self.description = description
        self.items = items
        self.furniture = furniture
        self.creatures = creatures
        self.exits = exits

    def describe(self):
        print(f"\nRoom: {self.name}")
        print(f"{self.description}")
        print(f"Items: {', '.join(self.items) if self.items else 'None'}")
        print(f"Furniture: {', '.join(self.furniture) if self.furniture else 'None'}")
        print(f"Creatures: {', '.join(self.creatures) if self.creatures else 'None'}")
        print(f"Exits: {', '.join(self.exits) if self.exits else 'None'}\n")

def room_loop(current_room, game_name, game_data):
    """Main room loop accepting game_name and game_data as inputs."""
    clear_screen() # Clears previous room when entering new one
    room = rooms.get(current_room)
    if room is None:
        print(f"Invalid room: {current_room}")
        return None
    else:
        room.describe()
        print(f"Health: {game_data['health']}/100 ")
        print("1. Move")
        print("2. Attack")
        print("3. Inventory")
        print("4. Pickup")
        print("5. Eat")
        print("6. Save/Exit")

    while True:
        command = input("What would you like to do? ").lower().strip()
        if command == "move" or command == "1":
            df = pd.read_excel(
                fr"C:\Users\jo\Desktop\Python\Excercises\Basic Dungeon Word Game\Orc Dungeon Game\Orc Dungeon Game\Orc Dungeon Game\saves\{game_name}\Orc_Fortress_Rooms.xlsx"
            )
            df.columns = df.columns.str.strip()

            if not room.creatures:

                # Get current room's data
                room_row = df[df['RoomID'].str.strip().str.upper() == current_room.upper()].iloc[0]

                # Parse exits
                exit_string = room_row['Exits']
                try:
                    if '=' in exit_string:
                        exits = dict(
                            exit_pair.strip().lower().split('=')
                            for exit_pair in exit_string.split(',')
                            if '=' in exit_pair
                        )
                    else:
                        exits = {exit.strip().lower(): None for exit in exit_string.split(',')}
                except Exception as e:
                    print(f"Error parsing exits: {e}")
                    exits = {}

                direction = input("Which direction? ").strip().lower()

                if direction in exits:
                    # Clear screen BEFORE moving
                    clear_screen()

                    if current_room == "X4Y2" and direction == "forward":
                        # Start boss battle
                            trigger_gatehouse_boss_battle(game_data)
                            if game_data["health"] <= 0:
                                return None  # Player died in boss fight
                            # Mark boss as defeated if alive after battle
                            else:
                                game_data["boss_defeated"] = True
                                trigger_ending()

                    # Move to the next room
                    if exits[direction]:
                        current_room = exits[direction]
                    else:
                        current_room = move(direction, current_room)

                    return current_room  # Return to trigger room redraw

                else:
                    print("You can not go that way, choose one of the available routes")

            else:
                print("You cannot leave... there are enemies close by")
            save_player_data(game_name, game_data)
        elif command == "attack" or command == "2":
            if not room.creatures:
                print("There are no enemies to fight.")
            else:
                print("Enemies:", ", ".join(room.creatures))
                target = input("Which enemy do you want to attack? ").strip().lower()

                matched_enemy = None
                for creature in room.creatures:
                    if creature.lower() == target:
                        matched_enemy = creature
                        break

                if matched_enemy:
                    combat(Player(game_name), matched_enemy, game_data)
                    room.creatures.remove(matched_enemy)

                    # Save updated room
                    room_file = os.path.join("saves", game_name, "Orc_Fortress_Rooms.xlsx")
                    room_df = pd.read_excel(room_file)
                    room_index = room_df[room_df["RoomID"] == current_room].index
                    if not room_index.empty:
                        updated_creatures = [c for c in room.creatures]
                        room_df.at[room_index[0], "Creatures"] = ", ".join(updated_creatures) if updated_creatures else None
                        room_df.to_excel(room_file, index=False)
                else:
                    print(f"'{target}' not found in this room.")

        elif command == "inventory" or command == "3":
            inventory_path = os.path.join("saves", game_name, "Orc_Fortress_Player_Inventory.xlsx")
            inventory = pd.read_excel(inventory_path)

            print("\n--- INVENTORY ---")
            print(inventory)

            # Load equipped items
            equipped_weapon = game_data.get("weapon", "None")
            equipped_armour = game_data.get("armour", "None")

            # Set default stat values
            w_damage, w_desc = "N/A", "None equipped"
            a_defense, a_desc = "N/A", "None equipped"

            # Use full paths to avoid file not found errors
            weapon_stats_file = r"C:\Users\jo\Desktop\Python\Excercises\Basic Dungeon Word Game\Orc Dungeon Game\Orc_Fortress_Weapons.xlsx"
            armour_stats_file = r"C:\Users\jo\Desktop\Python\Excercises\Basic Dungeon Word Game\Orc Dungeon Game\Orc_Fortress_Armour.xlsx"

            # Load weapon stats
            if os.path.exists(weapon_stats_file) and isinstance(equipped_weapon, str) and equipped_weapon.strip().lower() != "none":

                df_weapons = pd.read_excel(weapon_stats_file)
                match = df_weapons["Name"].astype(str).str.strip().str.lower() == equipped_weapon.strip().lower()
                if match.any():
                    weapon_row = df_weapons[match].iloc[0]
                    w_damage = weapon_row["Damage"]
                    w_desc = weapon_row["Description"]
                else:
                    print(f"[WARNING] Weapon '{equipped_weapon}' not found in weapons file.")

            # Load armour stats
            if os.path.exists(armour_stats_file) and isinstance(equipped_armour, str) and equipped_armour.strip().lower() != "none":

                df_armour = pd.read_excel(armour_stats_file)
                match = df_armour["Name"].astype(str).str.strip().str.lower() == equipped_armour.strip().lower()
                if match.any():
                    armour_row = df_armour[match].iloc[0]
                    a_defense = armour_row["Defense"]
                    a_desc = armour_row["Description"]
                else:
                    print(f"[WARNING] Armour '{equipped_armour}' not found in armour file.")

            # Show equipped items and their stats
            print("\n--- EQUIPPED ---")
            print(f"Weapon: {equipped_weapon} | Attack Damage: {w_damage} | {w_desc}")
            print(f"Armour: {equipped_armour} | Defense: {a_defense} | {a_desc}")

            # Equip prompt
            choice = input("\nDo you want to equip a Weapon or Armour? (type 'weapon', 'armour', or 'no'): ").strip().lower()

            if choice == "weapon":
                weapons = inventory["Weapons"].dropna().astype(str).str.strip()
                weapons = [w for w in weapons if w != ""]
                if not weapons:
                    print("You have no weapons to equip.")
                else:
                    print("Available weapons:")
                    for i, weapon in enumerate(weapons):
                        print(f"{i + 1}. {weapon}")
                    selected = input("Enter number to equip: ").strip()
                    if selected.isdigit() and 1 <= int(selected) <= len(weapons):
                        chosen = weapons[int(selected) - 1]
                        game_data["weapon"] = chosen
                        print(f"Equipped: {chosen}")
                        
                    else:
                        print("Invalid selection.")

            elif choice == "armour":
                armours = inventory["Armour"].dropna().astype(str).str.strip()
                armours = [a for a in armours if a != ""]
                if not armours:
                    print("You have no armour to equip.")
                else:
                    print("Available armour:")
                    for i, armour in enumerate(armours):
                        print(f"{i + 1}. {armour}")
                    selected = input("Enter number to equip: ").strip()
                    if selected.isdigit() and 1 <= int(selected) <= len(armours):
                        chosen = armours[int(selected) - 1]
                        game_data["armour"] = chosen
                        print(f"Equipped: {chosen}")
                        
                    else:
                        print("Invalid selection.")

            elif choice == "no":
                print("No equipment changes made.")
            else:
                print("Invalid input. Please type 'weapon', 'armour', or 'no'.")

        elif command == "pickup" or command == "4":
            if not room.items:
                print("There are no items to pick up.")
            else:
                print("Available items:", ", ".join(room.items))
                item_input = input("Which item do you want to pick up? ").strip().lower()

                # Match input to actual item (case-insensitive)
                matched_item = None
                for it in room.items:
                    if it.lower() == item_input:
                        matched_item = it
                        break

                if matched_item:
                    # Load inventory
                    inventory_path = os.path.join("saves", game_name, "Orc_Fortress_Player_Inventory.xlsx")
                    inventory_df = pd.read_excel(inventory_path)

                    # Categorize and add item
                    weapons = ["Rusty Shiv", "Torch", "Orc Dagger", "Broken Sword", "Warg Fang Blade", "Rusted Short Sword"]
                    armours = ["Tattered Cloak", "Leather Jerkin", "Guards Helmet", "Chainmail Scraps"]
                    food_items = ["Bread", "Rat Meat", "Healing Mushroom", "Rotting Apple"]
                    if matched_item in weapons:
                        col = "Weapons"
                    elif matched_item in armours:
                        col = "Armour"
                    elif matched_item in food_items:
                        col = "Food"
                    else:
                        col = "Items"
                    placed = False
                    for idx in range(len(inventory_df)):
                        if pd.isna(inventory_df.at[idx, col]) or inventory_df.at[idx, col] == "":
                            inventory_df[col] = inventory_df[col].astype("object")
                            inventory_df.at[idx, col] = matched_item
                            placed = True
                            break

                    if not placed:
                        new_row = {"Weapons": None, "Armour": None, "Items": None}
                        new_row[col] = matched_item
                        inventory_df = pd.concat([inventory_df, pd.DataFrame([new_row])], ignore_index=True)
                    inventory_df.to_excel(inventory_path, index=False)
                    print(f"{matched_item} added to {col}.")

                    # Remove from room object
                    room.items.remove(matched_item)

                    # Save updated room file
                    room_file = os.path.join("saves", game_name, "Orc_Fortress_Rooms.xlsx")
                    room_df = pd.read_excel(room_file)

                    room_index = room_df[room_df["RoomID"] == current_room].index
                    if not room_index.empty:
                        updated_items = [i for i in room.items]
                        room_df.at[room_index[0], "Items"] = ", ".join(updated_items) if updated_items else None
                        room_df.to_excel(room_file, index=False)

                else:
                    print(f"'{item_input}' not found in this room.")
        elif command == "eat" or command == "5":
            inventory_path = os.path.join("saves", game_name, "Orc_Fortress_Player_Inventory.xlsx")
            food_stats_file = r"C:\Users\jo\Desktop\Python\Excercises\Basic Dungeon Word Game\Orc Dungeon Game\Orc_Fortress_Food.xlsx"
            if not os.path.exists(food_stats_file):
                print("Food stats file not found.")
                continue

            # Load inventory
            inventory_df = pd.read_excel(inventory_path)
            food_inventory = inventory_df["Food"].dropna().astype(str).str.strip()
            food_inventory = [f for f in food_inventory if f]

            if not food_inventory:
                print("You have no food in your inventory.")
                continue

            # Load food healing values
            food_stats_df = pd.read_excel(food_stats_file)
            food_stats_df["Name"] = food_stats_df["Name"].astype(str).str.strip()
            food_heal_map = dict(zip(food_stats_df["Name"].str.lower(), food_stats_df["Health"]))

            print("Available food:")
            for i, food in enumerate(food_inventory):
                print(f"{i + 1}. {food}")

            choice = input("Enter the number of the food to eat: ").strip()
            if choice.isdigit() and 1 <= int(choice) <= len(food_inventory):
                selected_food = food_inventory[int(choice) - 1]
                heal_value = food_heal_map.get(selected_food.lower(), 0)

                # Update player health
                current_health = game_data.get("health", 100)
                new_health = min(100, current_health + heal_value)
                game_data["health"] = new_health

                print(f"You ate {selected_food}. HP changed by {heal_value}. Current HP: {new_health}")

                # Remove the food item from inventory
                food_index = inventory_df[inventory_df["Food"].astype(str).str.strip() == selected_food].index
                if not food_index.empty:
                    inventory_df.at[food_index[0], "Food"] = None
                    inventory_df.to_excel(inventory_path, index=False)
                    
            else:
                print("Invalid selection.")

        elif command == "save/exit" or command == "6":
            save_player_data(game_name, game_data)  # Save the player's data
            print("Game saved. Exiting...")
            return None

        else:
            print("Unknown command.")

def move(direction, current_room):
    """Move in the specified direction and return the new room id."""
    x = int(current_room[1])
    y = int(current_room[3])

    if direction.lower() == "left":
        y += 1
    elif direction.lower() == "right":
        y -= 1
    elif direction.lower() == "forward":
        x += 1
    elif direction.lower() == "backwards":
        x -= 1

    new_room = f"X{x}Y{y}"

    if new_room in rooms:
        return new_room
    else:
        print("You can't go that way.")
        return current_room

# ==== PLAYER CLASSES ====
class Player:
    def __init__ (self, name):
        self.name = name
        self.health = 100
        self.inventory = []
        self.weapon = None #Player starts unarmed
        self.armour = None #Player starts with no armour
    def take_damage(self, amount):
        # If player has armour, reduce incoming damage
        defence = self.armour.defence if self.armour else 0
        damage_taken = max(0, amount - defence)  # Damage can't go below 0
        self.health -= damage_taken  # Subtract damage from health
        print(f"{self.name} takes {damage_taken} damage (Health: {self.health})")

    def attack(self, enemy):
        # Use weapon's damage value if available, otherwise do 1 damage
        damage = self.weapon.damage if self.weapon else 1
        print(f"{self.name} attacks {enemy.name} for {damage} damage!")
        enemy.take_damage(damage)  # Inflict damage on the enemy
def save_player_data(game_name, game_data):
    save_dir = os.path.join("saves", game_name)
    player_file = os.path.join(save_dir, "Orc_Fortress_Player.xlsx")
    json_file = os.path.join(save_dir, "SaveData.json")  # <--- This line ensures json_file is defined

    # Defensive check for missing save directory
    if not os.path.exists(save_dir):
        print(f"[ERROR] Save directory '{save_dir}' not found. Data could not be saved.")
        return

    # Save to Excel
    if os.path.exists(player_file):
        df = pd.read_excel(player_file)
        required_columns = {"Attribute", "Value"}

        if required_columns.issubset(df.columns):
            updates = {
                "Name": game_data.get("name", ""),
                "Location": game_data.get("location", ""),
                "Health": game_data.get("health", ""),
                "Armour": game_data.get("armour", ""),
                "Weapon": game_data.get("weapon", "")
            }

            for attribute, value in updates.items():
                df.loc[df["Attribute"] == attribute, "Value"] = str(value)

            df.to_excel(player_file, index=False)
            print(f"Player data saved to {player_file}")
        else:
            print("The save file does not have 'Attribute' and 'Value' columns.")
    else:
        print("Excel player file not found.")

    # Save to JSON
    with open(json_file, "w") as f:
        json.dump(game_data, f, indent=4)
        print(f"Game data saved to {json_file}")
# Combat Functions
def load_enemy_stats(enemy_name):
    enemy_stats_file = r"C:\Users\jo\Desktop\Python\Excercises\Basic Dungeon Word Game\Orc Dungeon Game\Orc_Fortress_Enemies.xlsx"
    if not os.path.exists(enemy_stats_file):
        print("[ERROR] Enemy stats file not found.")
        return None

    df_enemies = pd.read_excel(enemy_stats_file)
    match = df_enemies["Name"].astype(str).str.strip().str.lower() == enemy_name.strip().lower()

    if match.any():
        return df_enemies[match].iloc[0]
    else:
        print(f"[WARNING] Enemy '{enemy_name}' not found.")
        return None
def combat(player, enemy_name, game_data):
    
    # Load enemy stats
    enemy_df = pd.read_excel("C:\\Users\\jo\\Desktop\\Python\\Excercises\\Basic Dungeon Word Game\\Orc Dungeon Game\\Orc_Fortress_Enemies.xlsx")
    match = enemy_df["Name"].astype(str).str.strip().str.lower() == enemy_name.strip().lower()
    if not match.any():
        print("Enemy data not found.")
        return

    enemy_stats = enemy_df[match].iloc[0]
    enemy_health = int(enemy_stats["Health"])
    enemy_attack = int(enemy_stats["Attack"])

    print(f"\n--- BATTLE: You vs {enemy_name} ---")

    # Player stats
    weapon_file = r"C:\\Users\\jo\\Desktop\\Python\\Excercises\\Basic Dungeon Word Game\\Orc Dungeon Game\\Orc_Fortress_Weapons.xlsx"
    armour_file = r"C:\\Users\\jo\\Desktop\\Python\\Excercises\\Basic Dungeon Word Game\\Orc Dungeon Game\\Orc_Fortress_Armour.xlsx"
    weapon_name = game_data.get("weapon", "")
    armour_name = game_data.get("armour", "")

    weapon_name = str(weapon_name).strip() if pd.notna(weapon_name) else ""
    armour_name = str(armour_name).strip() if pd.notna(armour_name) else ""

    weapon_damage = 1
    player_defense = 0

    if weapon_name and weapon_name.lower() != "none":
        df = pd.read_excel(weapon_file)
        match = df["Name"].astype(str).str.strip().str.lower() == weapon_name.lower()
        if match.any():
            weapon_damage = int(df[match].iloc[0]["Damage"])
        else:
            print(f"You are wielding '{weapon_name}', but its stats couldn't be found. Defaulting to 1 damage.")
    else:
        print("You are fighting unarmed! Your attacks deal only 1 damage.")

    if armour_name and armour_name.lower() != "none":
        df = pd.read_excel(armour_file)
        match = df["Name"].astype(str).str.strip().str.lower() == armour_name.lower()
        if match.any():
            player_defense = int(df[match].iloc[0]["Defense"])
        else:
            print(f"You are wearing '{armour_name}', but its stats couldn't be found. No defense bonus applied.")
    else:
        print("You are not wearing any armour! You are fully exposed to enemy attacks.")

    raw_health = game_data.get("health", 100)
    player_health = int(raw_health) if pd.notna(raw_health) else 100

    while player_health > 0 and enemy_health > 0:
        print(f"\nYour HP: {player_health} | {enemy_name} HP: {enemy_health}")
        print("Choose your action:")
        print("1. Stab (Fast, low damage)")
        print("2. Slash (Slow, high damage)")
        print("3. Dodge (Avoid attack, counter if successful)")
        print("4. Block (Reduce damage taken)")

        action = input("Your move: ").strip().lower()
        dodge = False
        block = False
        damage_dealt = 0
        damage_taken = 0

        if action == "stab" or action == "1":
            damage_dealt = weapon_damage // 2
            enemy_health -= damage_dealt
            print(f"You stab the {enemy_name} for {damage_dealt} damage!")

        elif action == "slash" or action == "2":
            damage_dealt = weapon_damage + 2
            enemy_health -= damage_dealt
            print(f"You slash the {enemy_name} for {damage_dealt} damage!")

        elif action == "dodge" or action == "3":
            if random.random() < 0.6:
                print(f"You successfully dodge and counterattack the {enemy_name}!")
                damage_dealt = weapon_damage * 2
                enemy_health -= damage_dealt
                print(f"Your counter hits for {damage_dealt} damage!")
            else:
                print("You attempt to dodge but fail!")
                damage_taken = max(0, enemy_attack - player_defense)
                player_health -= damage_taken
                print(f"The {enemy_name} hits you for {damage_taken} damage!")

        elif action == "block" or action == "4":
            print("You raise your guard to block.")
            damage_taken = max(0, enemy_attack - player_defense)
            damage_taken = damage_taken // 2  # block halves the reduced damage
            player_health -= damage_taken
            print(f"The {enemy_name} attacks, but you block most of it! You take {damage_taken} damage.")

        else:
            print("Invalid action. You miss your turn!")

        # Enemy attack if not already handled (e.g., during dodge or block)
        if action not in ["3", "dodge", "4", "block"]:
            damage_taken = max(0, enemy_attack - player_defense)
            player_health -= damage_taken
            print(f"The {enemy_name} attacks and deals {damage_taken} damage!")

        print(f"End of Turn Status: You: {player_health} HP | {enemy_name}: {enemy_health} HP")

    if player_health <= 0:
        print("\nYou have been slain... Game Over.")
        game_data["health"] = 0
        exit
    else:
        print(f"\nYou have slain the {enemy_name}!")
        game_data["health"] = player_health


# Inventory
columns = ['Items', 'Weapons', 'Armour']
Inventory_df = pd.DataFrame(columns=columns)
Inventory_df.loc[0] = [None, None, None]
Inventory_df.to_excel('Orc_Fortress_Player_Inventory.xlsx', index=False, engine = 'openpyxl')

# ==== STARTING THE GAME ====
if __name__ == '__main__':
    game_name, game_data = main_menu()

    #Drawing in the Document for the Different Rooms
file_path_room = os.path.join("saves", game_name, "Orc_Fortress_Rooms.xlsx")
# Load the Excel file
room_data = pd.read_excel(file_path_room)

rooms = {}
for _, row in room_data.iterrows():
    room_id = row["RoomID"]
    room_name = row["Name"]
    room_description = row["Description"]

    items = row["Items"].split(",") if pd.notna(row["Items"]) else []
    furniture = row["Furniture"].split(",") if pd.notna(row["Furniture"]) else []
    creatures = row["Creatures"].split(",") if pd.notna(row["Creatures"]) else []
    exits = row["Exits"].split(",") if pd.notna(row["Exits"]) else []

    items = [item.strip() for item in items]
    furniture = [f.strip() for f in furniture]
    creatures = [c.strip() for c in creatures]
    exits = [e.strip() for e in exits]

    rooms[room_id] = Room(room_name, room_description, items, furniture, creatures, exits)

# ==== LOAD PLAYER DATA ====
game_data = load_player_data(game_name)

# Get current location from player file
location = game_data.get("location", "X0Y0")

# === TUTORIAL ===
if location == "X0Y0":
    import subprocess
    subprocess.run([
        "python", 
        r"C:\Users\jo\Desktop\Python\Excercises\Basic Dungeon Word Game\Orc Dungeon Game\Tutorial_for_Orc_Dungeon_Game\Tutorial_for_Orc_Dungeon_Game.py",
        game_name
    ])
    
    # Reload updated location from Excel after tutorial runs
    game_data = load_player_data(game_name)
    location = game_data.get("location", "X1Y2")
else:
    # Defensive check in case tutorial failed to update
    if pd.isna(location) or not isinstance(location, str) or location.strip() == "":
        print("Warning: Invalid or missing location in save. Defaulting to X1Y2.")
        location = "X1Y2"
        game_data["location"] = location
        save_player_data(game_name, game_data)

current_room = location

# ==== FREE PLAY LOOP ====
while True:
    next_room = room_loop(current_room, game_name, game_data)
    if next_room is None:
        print("Exiting the game...")
        break
    current_room = next_room
    game_data["location"] = current_room  # Keep updated
    save_player_data(game_name, game_data)
