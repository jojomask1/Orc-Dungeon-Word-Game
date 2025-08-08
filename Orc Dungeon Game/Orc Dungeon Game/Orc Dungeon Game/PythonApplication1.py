import random
import pandas as pd

def trigger_gatehouse_boss_battle(game_data):
    print("\nYou push against the heavy wooden bar of the gatehouse door...")
    print("It groans loudly, echoing through the fortress like a war horn.")
    print("Suddenly, footsteps thunder behind you. You're not alone.")
    print("The door creaks open slightly and then slams shut as a monstrous figure charges at you!")
    print("BOSS ENCOUNTER: Warlord Urzok!")

    enemy_name = "Warlord Urzok"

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

        # Enemy attacks
        hit = max(0, enemy_attack - player_defense)
        player_health -= hit
        print(f"Urzok hits you for {hit}!")

    if player_health <= 0:
        print("You fall before Warlord Urzok...")
    else:
        print("You defeated Warlord Urzok!")
    game_data["health"] = max(0, player_health)
