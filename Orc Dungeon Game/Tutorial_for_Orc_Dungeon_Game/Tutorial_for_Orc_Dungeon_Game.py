# Creates a Function where by pressing space the next line of text apears.
import msvcrt  # Windows-only module to detect keypresses
import sys     # Used here to control output formatting in the terminal
import pandas as pd
import os
 
# Get the game_name from the command line
if len(sys.argv) < 2:
    print("No game name provided.")
    sys.exit(1)

game_name = sys.argv[1]
save_path = os.path.join("saves", game_name)
player_file = os.path.join(save_path, "Orc_Fortress_Player.xlsx")
file_path = r"C:\Users\jo\Desktop\Python\Excercises\Basic Dungeon Word Game\Orc Dungeon Game\Orc_Fortress_Rooms.xlsx"  # Put your Excel file path here
 
# Load the Excel file
df = pd.read_excel(file_path)


def continue_prompt():
    # Prompt the user to press SPACE to continue, without a newline
    print("\nPress SPACE to continue...", end='', flush=True)

    while True:
        key = msvcrt.getch()  # Wait for a keypress
        if key == b' ':       # If the key pressed is the space bar
            # Move the cursor to the beginning of the line, overwrite the text with spaces, then return to the start
            sys.stdout.write('\r' + ' ' * 30 + '\r')  # Clears the line by writing 30 blank spaces
            sys.stdout.flush()  # Force output to appear immediately
            break  # Exit the loop to continue the game

# Tutorial Text
name = input("What is your name hero? ").strip()
print("Your vison slowly becomes acounstomed to the darkness and you begin to make out the shape of chains on the walls around you and an iron gate to your right. Moonlight faintly filters through a barred window to your left. You are alone and trapped.")
continue_prompt()
print("As you sit back against the rough stone wall you remember the events that led you to become trapped here.")
continue_prompt()
print("The ambush in the forrest. The fight under the trees against the feared orcish tribesman of the Kingdom of Ur-Maghul. Finally the gutrenching sites of your fellow coutnrymen and friends butchered around you.")
continue_prompt()
print("You dont know why you were spared that day but you feared for the worst. Tales of these monsters consuming human flesh was not unheard of and the sounds of pitiful wails all around you mixed with the garbled rawrs of feasting and celebrating echoed from above... was this truly to be your fate...")
continue_prompt()
print(f"Damn if it would be, you were \033[93m{name}\033[0m a Knight of the Kingdom of Thalorand and would not be cowed by the likes of these verman. You must find a way to escape!")
continue_prompt()
print(f"\033[93m{name}\033[0m, your adventure starts here. This is a word directed game which enablkes you to choose your path as you try to escape the keep of the Orcish enemies. Along the way there will be enemies to fight, loot to gather and equip for fights and new rooms to explore.")
print("Every Time you enter a room you will be given 6 options:")
print("1. Move")
print("2. Attack")
print("3. Inventory")
print("4. Pickup")
print("5. Eat")
print("6. Save/Exit")
print(f"To move  simply write the words \033[35mForward\033[0m, \033[35mBackwards\033[0m, \033[35mLeft\033[0m and \033[35mRight\033[0m depending on the options provided in the dialog.")
continue_prompt()
print("While attacking you will be given 4 options:")
print("1. Stab (Fast, low damage (Half of the weapon damage))")
print("2. Slash (Slow, high damage (+2 to weapon damage))")
print("3. Dodge (Avoid attack (60%), 2x counter if successful)")
print("4. Block (Reduce damage taken)")
continue_prompt()
print(f"Now goodluck \033[93m{name}\033[0m, theres no time to waste!")

# Free Play - Opening Scene
location = "X0Y0"

print("As you look around your cell you once more catch sight of the barred window to your \033[35mLeft\033[0m and the gated door to your \033[35mRight\033[0m. Which offers the best chance of escape?")
decision = input("Choose \033[35mLeft\033[0m or \033[35mRight\033[0m: ")

while location == "X0Y0":
    if decision.lower() == "left" or decision.lower() == "l":
        print("\nAs you get closer to the bars you notice the height of the window. Though you're tall, it strays beyond your reach.") 
        continue_prompt()
        print("Digging your feet into the wall, you attempt to pull yourself up. Grasping the bars, you catch a glimpse of the outside world, consumed by darkness.")
        continue_prompt()
        print("The solid bars feel immovable. Despite spots of rust, they're in good repair. Even if you had a file, it would take hours to cut through them... Time you do not have.")
        continue_prompt()
        print("Maybe the door holds more promise...")
        continue_prompt()
        decision = input("\nChoose again - \033[35mLeft\033[0m or \033[35mRight\033[0m: ")
        while  decision.lower() == "left":
            decision = input("You you have already gone \033[35mLEFT\033[0m maybe the doorway to your \033[35mRIGHT\033[0m will have more promise")

    elif decision.lower() == "right" or decision.lower() == "r":
        print("\nAs you near the door you run your hands along the bars, feeling for any imperfection.")
        continue_prompt()
        print("Your heart begins to sink as the strength of the iron becomes evident. Just as you start to turn away, moonlight reflects off a metal object in the straw.")
        continue_prompt()
        print("Bending down, you spot a slender \033[32mbroach pin\033[0m, likely dropped by a careless guard or looted from another prisoner.")
        continue_prompt()
        print("Snatching it up, you rush to the gate. Fitting it into the lock, you pray it doesn't break...")
        continue_prompt()
        print("After tense seconds of fumbling - click! The gate swings open.")
        continue_prompt()
        print("Seizing your opportunity, you throw yourself through the gap and into the corridor beyond.")

        # Move to next location
        location = "X1Y2"
        
        if os.path.exists(player_file):
            df = pd.read_excel(player_file)

            if "Attribute" in df.columns and "Value" in df.columns:
                df.loc[df["Attribute"] == "Name", "Value"] = name
                df.loc[df["Attribute"] == "Location", "Value"] = "X1Y2"  # or "Dungeon", etc.
                df.to_excel(player_file, index=False)
                print("Tutorial complete. You awaken in the Dungeon...")
            else:
                print("Player Excel file has incorrect format.")
        else:
            print(f"Player file not found: {player_file}")
        break

    else:
        decision = input("Invalid choice. Please enter \033[35mLeft\033[0m or \033[35mRight\033[0m: ")
            
