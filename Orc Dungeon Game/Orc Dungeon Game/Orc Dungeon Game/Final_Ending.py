import msvcrt
import sys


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

def trigger_ending():
    print("\nWalking away from your slain foe, you return your attention back to the gatehouse.")
    continue_prompt()
    print("With both hands you reach forward, gripping onto the locking bar, and give a grunt as you lift it clear from its brackets...")
    continue_prompt()
    print("...letting it fall to the ground with an almighty BANG!")
    continue_prompt()
    print("\nThe echo rolls through the fortress, but no enemies come. All is still.")
    continue_prompt()
    print("You swing the door open and stare across the open plains before you.")
    continue_prompt()
    print("The flicker of the rising sun glows faintly on the horizon.")
    continue_prompt()
    print("\nFor the first time in days, you breathe the fresh air of freedom.")
    continue_prompt()
    print("Bloodied... bruised... but alive.")
    continue_prompt()
    print("\nYou step forward.")
    continue_prompt()
    print("Out of the darkness...")
    continue_prompt()
    print("...into the light.")
    continue_prompt()
    print("Looking back you vow to return one day with a host of your people to flush these vermine from this land but until then you just enjoy the sense of freedom and begin the long march home...")
    continue_prompt()
    print("\n=== THE END ===")
    input("\nPress Enter to exit...")
    quit
