# ===== GAME STATE USED FOR MEMORY & LOGIC =====
hall_visited = False
has_sword = False        
passage_visited = False  
lever_pulled = False  
passage_secret_door_open = False    
has_key = False         
library_bookcase_open = False
library_visited = False                    
pantry_chest_opened = False 
cellar_visited = False
cellar_chest_opened = False
upper_passage_visited = False   # top corridor after the library
armory_visited = False       # first time text vs short text
armory_chest_opened = False  # so chest not infinite loot
library_post_cellar_enemy_done = False   # only 1 hard-coded fight after cellar
pantry_post_chest_enemy_done = False     # only 1 hard-coded fight after pantry chest

# ===== DEV MODE =====
DEV_START_ROOM = "dragon_room"   # change this while testing!
# ===== DEV MODE =====


# Clear Text function
import os
import time
import sys

def clear_screen():
    os.system("cls")  # VS Code / Windows


import sys, time

def slow(text, speed=0.02):
    for ch in text:
        sys.stdout.write(ch)
        sys.stdout.flush()
        time.sleep(speed)
    print()

def slow2(text, speed=0.04):  # slower
    for ch in text:
        sys.stdout.write(ch)
        sys.stdout.flush()
        time.sleep(speed)
    print()

def slow3(text, speed=0.08):  # very slow dramatic
    for ch in text:
        sys.stdout.write(ch)
        sys.stdout.flush()
        time.sleep(speed)
    print()


def slow(text, delay=0.02):
    """typewriter text helper"""
    for ch in text:
        sys.stdout.write(ch)
        sys.stdout.flush()
        time.sleep(delay)
    print()   # finish line

def rumble():
    """little shaking / rumble effect"""
    slow("... r u m b l e ...", 0.05)
    slow("......RUMBLE......", 0.04)
    slow("... rumble fades ...", 0.03)


def show_title_screen():
    ascii_art = r"""⠀⠀
             /   /            ^               ^             /\                
            / \\__          //               \\          __// \                
           /  |_  \         | \   /     \   / |         /  _|  \               
          /  /  \  \         \  \/ \---/ \/  /         /  /     \              
         /  /    |  \         \  \/\   /\/  /         /  |       \             
        /  /     \   \__       \ ( 0\ /0 ) /       __/   /        \            
       /  /       \     \___    \ \_/|\_/ /    ___/     /\         \           
      /  /         \_)      \___ \/-\|/-\/ ___/      (_/\ \      `  \          
     /  /           /\__)       \/  oVo  \/       (__/   ` \      `  \         
    /  /           /,   \__)    (_/\ _ /\_)    (__/         `      \  \        
   /  '           //       \__)  (__V_V__)  (__/                    \  \        
  /  '  '        /'           \   |{___}|   /         .              \  \      
 /  '  /        /              \/ |{___}| \/\          `              \  \     
/     /        '       .        \/{_____}\/  \          \    `         \  \    
     /                ,         /{_______}\   \          \    \         \      
Do you dare to enter?: _"""
    print(ascii_art)


# Defining a game loop so it doesn't exit. Current room changes everytime player changes room. 
def main():
    clear_screen()
    current_room = "dragon_room"   # start in the hall
    playing = True

    while playing:
        clear_screen()

         # ---- TITLE SCREEN FIRST ----
        show_title_screen()
        command = input("\nType 'start' to begin or 'quit' to exit: ").strip().lower()

        while command not in ["start", "quit"]:
            print("I don't understand that. Try 'start' or 'quit'.")
            command = input("Type 'start' to begin or 'quit' to exit: ").strip().lower()

        if command == "quit":
            print("\nMaybe next time. The dungeon fades away...")
            return  # end program completely

        if current_room == "hall":
            current_room = hall()
        elif current_room == "passage":
            current_room = passage()
        elif current_room == "pantry":
            current_room = pantry()
        elif current_room == "library":
            current_room = library()
        elif current_room == "cellar":         
            current_room = cellar()
        elif current_room == "upper_passage": 
            current_room = upper_passage()
        elif current_room == "armory":
            current_room = armory()
        elif current_room == "dragon_room":
            current_room = dragon_room()
        elif current_room == "end":
            playing = False
        else:
            print("You wake up at your desk, you forgot you were learning Python with the Brian and he marked you absent for being late. Try Sleeping again?")
            playing = False

import random

player_life = 50
player_strength = 40 
potions = 0
items_in_chests = ["small dagger","potion","sheild","potionx2","greatsword","armor"]

def chest():

    global player_life
    global player_strength
    global potions

    random_number = random.randint(0,len(items_in_chests)-1)
    random_item = items_in_chests[random_number]

    if random_item == "small dagger":
        print("you got a small dagger its not much but you feel safer")  
        print ("strength increased by 10")
        player_strength += 10
        return player_strength
    
    elif random_item == "potion":
        print("you got a Potion")
        potions += 1
        print(f"your current potions are now {potions} potions")
        return potions
    
    elif random_item == "sheild":
        print("you got a Sheild")
        print ("your defences are stronger and have increased by 10")
        player_life += 10
        print(f"your current life is now {player_life}")
        return player_life
    
    elif random_item == "potionx2":
        print("you got 2 Potions might be useful for later")
        potions += 2
        print(f"your current potions are now {potions} potions")
        return potions
    
    elif random_item == "greatsword":
        print("you got a Great Sword you feel stronger")  
        print ("strength increased by 20")
        player_strength += 20
        return player_strength
    
    elif random_item == "armor":
        print("you got some Armor")
        print ("your defences are stronger and have increased by 25")
        player_life += 25
        print(f"your current life is now {player_life}")
        return player_life



### battle system thing (prob.ly typed bits wrong sorry)
import random

# enemy list (same order you already had)
enemy_types = [
    ["Goblin", 20, 5],
    ["Skeleton Archer", 25, 6],
    ["Venom Spider", 30, 7],
    ["Fire Imp", 35, 8],
    ["Mimic Chest", 40, 9],
    ["Dragon", 65, 12]   # <-- dragon stronger for final fight
]

def fight(enemy_index):
    """ picks enemy from the list n starts the fight loop """
    en_name, en_hp, en_atk = enemy_types[enemy_index]
    return battle(en_name, en_hp, en_atk)

def battle(enemy_type, enemy_life, enemy_attack):
    global player_life, player_strength, potions, potion_heal

    slow(f"\nA **{enemy_type}** jumps out at you!", 0.02)
    slow("Get ready...", 0.03)

    # loop until someone dies
    while player_life > 0 and enemy_life > 0:

        act = input("\n(fight / potion / check): ").strip().lower()

        # ==== FIGHT ====
        if act == "fight":
            dmg = random.randint(0, player_strength)
            enemy_life -= dmg
            slow(f"You strike for {dmg} dmg. Enemy now at {enemy_life}hp.")

        # ==== USE POTION ====
        elif act == "potion":
            if potions > 0:
                potions -= 1
                player_life += potion_heal
                slow(f"You drink a potion (+{potion_heal}). Life = {player_life}")
            else:
                slow("No potions left.")

        # ==== CHECK STATS ====
        elif act == "check":
            print(f"\nYour HP: {player_life}")
            print(f"{enemy_type} HP: {enemy_life}")
            print(f"Potions: {potions}")
            continue   # enemy does NOT hit you

        else:
            slow("uhh that doesnt do anyting")
            continue

        ## enemy hits back (unless u check)
        if enemy_life > 0 and player_life > 0:
            edmg = random.randint(0, enemy_attack)
            player_life -= edmg
            slow(f"The {enemy_type} hits you for {edmg}. Your HP now {player_life}")

    # ===== OUTCOME =====
    if enemy_life <= 0:
        slow(f"\nYou defeated the {enemy_type}!", 0.03)
        return True

    if player_life <= 0:
        slow("\nYou fall to the ground... game over.", 0.03)
        return False


# Main Hall Function - Moves the player to the room and provides description. 
def hall():
    global lever_pulled, hall_visited

    # FIRST TIME DESCRIPTION
    if not hall_visited:
        print("\nYou push the heavy metal gate, huffing but glad you’re out of the burning sun.")
        print("Your eyes try to adapt. Slowly, you see you’re in a big hall.")
        print("It's filled with moss, wild flowers and broken brickwork.")
        print("You whisper to yourself, 'No wonder that door was heavy… nobody’s been here in years.'")
        print("Sunlight peeks through the stained glass, its faded rays reaching halfway across the room.")
        print("Wait… is it evening already?")
        print("You see two metal-bolted doors: one to your LEFT, and one to your RIGHT.\n")
    else:
        # SHORT VERSION (every visit after the first)
        print("\nYou are back in the large, silent hall.")
        print("The two metal-bolted doors remain: LEFT and RIGHT.\n")

    # Mark hall as visited AFTER printing text
    hall_visited = True

    choice = input("Nothing to do here, let's try one of these doors): ").strip().lower()

    if choice == "left":
        return "passage"

    elif choice == "right":
        if lever_pulled:
            print("\nYou push against the right-hand door. This time it groans and slowly opens...")
            input("\nPress Enter to step through...")
            return "pantry"
        else:
            print("\nYou try the right-hand door, but it won't budge.")
            print("It seems to be sealed from the other side.")
            input("\nPress Enter to step away from the door...")
            return "hall"

    else:
        print("\nYou stand there unsure what to do, there are only two doors.")
        input("\nPress Enter to continue...")
        return "hall"



# Passage Function - Moves the player to the room and provides description. 
def passage():
    global passage_visited, has_sword, lever_pulled, passage_secret_door_open

    # === BRIGHT VERSION FIRST (player HAS the sword) === Python doesn't seem like like it
    if has_sword:
        print("\nYou re-enter the passage.")
        print("It feels different. All fourteen torches are now lit, flooding the corridor with warm light.")
        print("At the far end, a heavy stone door waits.")
        print("In its centre is a circular seal with a sword-shaped slot.\n")
        
            # ===== small random encounter in passage =====
    # 0.30 = 30% chance each time you enter this room
    if random.random() < 0.30:
        print("\nYou hear skittering above you. Something drops from the ceiling!")
        won = fight(2)   # 2 = Venom Spider
        if not won:
            slow("\nYou collapse on the cold stone. The passage goes silent.", 0.03)
            input("\nPress Enter to return to title screen...")
            return "end"


        choice = input("What do you do? (insert sword / pull lever / back): ").strip().lower()

        if choice in ["insert sword", "use sword", "sword", "insert"]:
            if not passage_secret_door_open:
                passage_secret_door_open = True
                print("\nYou slide the sword into the seal.")
                print("The stone glows faintly as ancient mechanisms grind into motion.")
                print("With a deep rumble, the hidden door slowly opens...")
            else:
                print("\nThe door is already open. The seal glows faintly.")
                input("\nPress Enter to step through...")
            return "library"

        elif choice in ["pull lever", "lever"]:
            print("\nYou pull the lever again. Nothing new happens.")
            input("\nPress Enter to continue...")
            return "passage"

        elif choice in ["back", "hall"]:
            return "hall"

        else:
            print("\nYou pause, unsure what to do.")
            return "passage"



# === DARK VERSION (player does NOT have the sword yet) ===
    # Shows LONG description on FIRST visit
    if not passage_visited:
        print("\nYou step into the passage. It’s narrow and cold.")
        print("Only four torches are lit, their flames twitching as if something moves behind the walls.")
        print("A metal lever sticks out from the stone.\n")
    else:
        # SHORT description on re-entry or pressing the lever
        print("\nYou are back in the dim passage.")
        print("Four torches flicker quietly. The metal lever waits on the wall.\n")

    # Passage variable is marked as visited AFTER showing the description
    passage_visited = True

    # ===== small random encounter in passage =====
    # 0.30 = 30% chance each time you enter this room
    if random.random() < 0.30:
        print("\nYou hear skittering above you. Something drops from the ceiling!")
        won = fight(2)   # 2 = Venom Spider
        if not won:
            slow("\nYou collapse on the cold stone. The passage goes silent.", 0.03)
            input("\nPress Enter to return to title screen...")
            return "end"


    # DARK version choices
    choice = input("What do you do? (pull lever / back): ").strip().lower()

    if choice in ["pull lever", "lever", "pull"]:
        if not lever_pulled:
            lever_pulled = True
            print("\nYou grasp the cold metal and pull the lever down.")
            print("Somewhere deeper in the dungeon, you hear a heavy rumble...")
            print("Dust shakes loose from the walls.")
            print("it seems the dungeon is shifting...")
            input("\nPress Enter to continue...")
        else:
            print("\nYou pull the lever again, but nothing new happens.")
            print("Whatever it controlled is already active.")
            input("\nPress Enter to continue...")

        return "passage"

    elif choice in ["back", "hall"]:
        return "hall"

    else:
        print("\nYou hesitate, unsure what to do.")
        input("Press Enter to continue...")
        return "passage"
    



def pantry():
    global has_sword, has_key, pantry_chest_opened
    global pantry_post_chest_enemy_done
    print("\nYou step into what looks like an old pantry.")
    print("Wooden shelves sag under the weight of mouldy food and broken crates.")
    print("The air is cold and stale, and you hear the faint scurry of rats.\n")

    # Describe the sword depending on whether the player took it before.
    if not has_sword:
        print("hidden at the back of the wall, you spot a gleam of metal — a sword lies there.")
    else:
        print("Nothing else here is useful.")

    # Describe the chest depending on whether it has been opened already.
    if pantry_chest_opened:
        print("Against the far wall stands an open chest, its contents already disturbed.\n")
    else:
        print("Beside it sits a heavy wooden chest secured with an iron lock.\n")

    # Ask the player what they want to do in the pantry.
    choice = input("What do you do? (take sword / open chest / back): ").strip().lower()


    # =========================================================
    #  TAKE SWORD
    # =========================================================
    if choice in ["take sword", "take", "sword"]:
        # If player has not taken the sword yet, give it to them.
        if not has_sword:
            has_sword = True  # Update the game state so Passage knows we have it.
            print("\nYou lift the sword from the crate.")
            print("It feels heavier than you expected, but somehow reassuring.")
            input("\nPress Enter to continue...")
        else:
            # Player already took the sword earlier.
            print("\nYou already took the sword. You tighten your grip on it.")
            input("\nPress Enter to continue...")

        # Stay in the pantry room after taking the sword.
        return "pantry"


    # =========================================================
    #  OPEN CHEST
    # =========================================================
    elif choice in ["open chest", "open", "chest"]:
        # If it's already open, there's nothing new to do here.
        if pantry_chest_opened:
            print("\nThe chest is already open. There's nothing else inside.")
            input("\nPress Enter to continue...")
        
        else:
            # Chest is closed. Can we open it?
            if has_key:
                # Player has the key (from a later room).
                pantry_chest_opened = True  # update state
                print("\nYou slide the key into the lock. It turns with a heavy click.")
                print("Inside you find bundles of old supplies and a wrapped item of importance...")
                input("\nPress Enter to reach into the chest...")

                # ===== one-time Mimic fight after chest =====
                if not pantry_post_chest_enemy_done:
                    print("\nThe wood under your hand suddenly twitches.")
                    print("The chest lid snaps like jaws, teeth made of splintered boards!")

                    won = fight(4)   # 4 = Mimic Chest in your enemy_types
                    if not won:
                        slow("\nYou feel the Mimic drag you into the dark... everything fades.", 0.03)
                        input("\nPress Enter to return to title screen...")
                        return "end"

                    pantry_post_chest_enemy_done = True
                    print("\nThe Mimic shudders and goes still, turning back into dead wood.")
                    input("Press Enter to step away from the ruined chest...")

            else:
                # Player doesn't have key yet.
                print("\nYou tug at the chest lid, but the iron lock holds firm.") 
                print("It looks like you'll need a key")
                input("\nPress Enter to continue...")

        # Stay in pantry after checking chest.
        return "pantry"



    elif choice in ["back", "hall"]:
        return "hall"

    else:
        print("\nYou hesitate, unsure what to do.")
        input("Press Enter to continue...")
        return "pantry"





def library():
    # gloabl stuuf  (room memory, flags etc)
    global library_bookcase_open, library_visited
    global library_post_cellar_enemy_done, cellar_visited

    # ==== room descripshun ====
    if not library_visited:
        print("\nYou step into the library. It's strangely clean, kinda weird...")
        print("Books from floor to roof. Candles burn even tho nobody lit them.")
        print("You say 'Hello?' and hear a low rumble from behind the shelves.\n")
        input("Press Enter to keep looking around...")

        print("\nIn the centre of the room, you notice an old stone pedestal.")
        print("Its surface begins to glow softly, lighting up carved symbols...")
        print("The candles around you flicker wildly for a moment.")
        input("\nPress Enter to continue...")

        library_visited = True  # first time only, after intro stuff

    else:
        if library_bookcase_open:
            print("\nYou are back inside the silent library.")
            print("The bookcase is still moved aside. Two paths are waiting.\n")
        else:
            print("\nYou are back in the library again. Nothing changed much.\n")

    # ==== if riddle NOT solved yet ====
    if not library_bookcase_open:

        choice = input("Do I even have time for this? (solve riddle / back): ").strip().lower()

            # ===== forced enemy after cellar visit =====
    if cellar_visited and not library_post_cellar_enemy_done:
        print("\nYou hear quick footsteps behind you, coming up from the cellar...")
        print("Something rushes between the shelves and knocks a stack of books over!")

        won = fight(1)   # 1 = Skeleton Archer (from your enemy_types list)
        if not won:
            slow("\nYou collapse between the shelves. The library goes dark...", 0.03)
            input("\nPress Enter to return to title screen...")
            return "end"

        library_post_cellar_enemy_done = True   # dont trigger again


        # accept any input that mentions 'riddle' in it
        if "riddle" in choice or choice in ["solve", "solve riddle"]:
            # === riddle list ===
            riddles = [
                {
                    "question": "I speak without a mouth and hear without ears. I have no body, but I come alive with wind. What am I?",
                    "answer": "echo"
                },
                {
                    "question": "The more you take, the more you leave behind. What am I?",
                    "answer": "footsteps"
                },
                {
                    "question": "What has keys but can't open locks?",
                    "answer": "piano"
                }
            ]

            correct = False

            # ask *all* riddles one by one
            for r in riddles:
                print("\n" + r["question"])
                user_answer = input("Your answer: ").strip().lower()

                if user_answer == r["answer"]:
                    print("Something is shifting...")
                    correct = True   # at least one right answer
                else:
                    print("The room falls silent for a moment.\n")

            # === solved? ===
            if correct:
                print("\nAll candles flame up bright!!")
                print("The room shakes a bit and a huge bookcase slides over...")
                print("Two paths reveal themselves:")
                print("A dark staircase going down to the LEFT.")
                print("A small passage going upward to the RIGHT.\n")

                library_bookcase_open = True
                input("press enter 2 cont...")
                return "library"   # reload with new menu

            else:
                print("\nYou didnt solve any of them. The candles dim down.")
                print("Nothing else happens.")
                input("press enter...")
                return "library"

        # === go back ===
        elif choice in ["back", "hall", "passage"]:
            return "passage"

        else:
            print("That dont really do anything here.")
            input("enter plsea...")
            return "library"

    # ==== riddle already solved, bookcase open ====
    else:
        move = input("Where you wanna go? (left / right / back): ").strip().lower()

        if move == "left":
            return "cellar"
        elif move == "right":
            return "upper_passage"
        elif move in ["back", "hall", "passage"]:
            return "passage"
        else:
            print("Library stays quiet...")
            input("enter...")
            return "library"




def cellar():
    global cellar_visited, cellar_chest_opened, has_key

    # ===== ROOM DESCRIPTION ------
    if not cellar_visited:
        print("\nYou descend a narrow stone staircase into a hidden cellar.")
        print("The air grows colder with each step, and the smell of damp stone fills your lungs.")
        print("Faint drips echo from somewhere in the dark.")
        print("At the far end of the room, you spot a sturdy wooden chest half-buried in shadow.\n")
    else:
        print("\nYou are back in the hidden cellar.")
        if cellar_chest_opened:
            print("The chest at the far end of the room lies open and empty.\n")
        else:
            print("The wooden chest still waits at the far end of the room.\n")

    cellar_visited = True

    # ===== PLAYER CHOICES =====
    choice = input("What do you do? (open chest / back): ").strip().lower()

    # ----- OPEN CHEST -----
    if choice in ["open chest", "open", "chest"]:
        if cellar_chest_opened:
            print("\nThe chest is already open. There's nothing else inside.")
            input("Press Enter to continue...")
            return "cellar"

        print("\nYou step cautiously towards the chest...")
        print("The wood creaks as you touch the lid.\n")

     
        chest() 

        #  give player cellar key for the Pantry chest
        if not has_key:
            print("\nBeneath the other items, you notice a small iron key.")
            print("You take the key. It might unlock something elsewhere in the dungeon.")
            has_key = True

        cellar_chest_opened = True

        input("\nPress Enter to continue...")
        return "cellar"

    # ----- GO BACK -----
    elif choice in ["back", "up", "library"]:
        return "library"

    # ----- Iwrong selection -----
    else:
        print("\nYou hesitate, unsure what to do.")
        input("Press Enter to continue...")
        return "cellar"

def upper_passage():
    global upper_passage_visited, statue_state

    # list of changing statue descriptions
    statue_texts = [
        "The knight statues all face forward, spears pointing straight.",
        "One knight looks slightly turned… you’re pretty sure it wasn’t like that before.",
        "Two of the statues seem closer to the middle than last time. Maybe your eyes playing tricks."
    ]

    # first time entering
    if not upper_passage_visited:
        print("\nYou climb up a narrow tower corridor.")
        print("Wind screams through cracked windows, slamming them open and shut on their own.")
        print("Lightning flashes outside, showing a row of knight statues for just a second.")
        print("Hard to tell but… did one of them move when the lights went off?\n")

        statue_state = 0
        upper_passage_visited = True

    else:
        print("\nYou are back in the upper passage.")
        print("Wind still bangs the windows. The whole place feels alive.") ### feel like we could renoevethis linf
        print(statue_texts[statue_state])
        print("")

        # rotate statue behaviour for next time
        statue_state = (statue_state + 1) % len(statue_texts)

            # ===== random enemy in upper passage (knights area) =====
    # bit higher chance here if you want, change 0.25 -> 0.4 etc
    if random.random() < 0.25:
        print("\nMetal scrapes on stone. One of the 'statues' steps off its plinth...")
        won = fight(0)   # 0 = Goblin, or swap to 1 for Skeleton Archer
        if not won:
            slow("\nYou hit the floor hard. The last thing you see is a shadow with a spear.", 0.03)
            input("\nPress Enter to return to title screen...")
            return "end"


    # choices
    choice = input("Where you wanna go? (forward / back): ").strip().lower()

    if choice in ["forward", "ahead", "next"]:
        return "armory"  # placeholder for next room
    elif choice in ["back", "down", "library"]:
        return "library"
    else:
        print("\nYou stand there listening to the wind and metal creaking...")
        input("press enter...")
        return "upper_passage"

def armory():
    # room memory + chest flag
    global armory_visited, armory_chest_opened

    print()  # blank line

    # ===== FIRST VISIT =====
    if not armory_visited:
        print("You step into a bright stone room. No windows, but somehow it’s full of light.")
        print("Weapon racks line the walls – bows, arrows, spears, swords, all perfectly arranged.")
        print("For a moment it almost feels safe, like a training hall…")
        print("Then you hear a low growl from somewhere above, and the floor gives a tiny shake.")
        print("Your chest feels heavy, like the air itself is pushing down on you.\n")
    else:
        # ===== SHORT TEXT FOR LATER =====
        print("You are back in the armory.")
        print("Weapons wait on the walls, and the air still feels thick and heavy.\n")

    # mark we have been here at least once
    armory_visited = True

    # tell player what they can do
    choice = input("What you do? (open chest / forward / back): ").strip().lower()

    # ====== OPEN CHEST ======
    if choice in ["open chest", "open", "chest"]:
        if armory_chest_opened:
            # already looted
            print("\nThe chest here is already open and empty.")
            print("You only see old splinters and dust inside.")
            input("\nPress Enter to continue...")
            return "armory"

        print("\nIn one corner you notice a heavy iron-bound chest.")
        print("You kneel down and pull it open. The hinges complain loudly.\n")

        # use your shared chest() loot function
        chest()   # this will print what item you got etc.

        armory_chest_opened = True
        input("\nYou close the lid again. Press Enter to continue...")
        return "armory"

    # ====== GO FORWARD → ROOF/DRAGON ROOM ======
    elif choice in ["forward", "roof", "dragon", "ahead", "next"]:
        print("\nYou walk to the far end of the armory.")
        print("A narrow staircase spirals upward, the stone worn smooth in the middle.")
        input("\nYou take a deep breath and start climbing... (Press Enter)")
        return "dragon_room"

    # ====== GO BACK TO UPPER PASSAGE ======
    elif choice in ["back", "return", "passage", "upper", "upper passage"]:
        print("\nYou decide to head back to the upper passage.")
        input("Press Enter to continue...")
        return "upper_passage"

    # ====== WRONG INPUT ======
    else:
        print("\nYou stand there for a moment, not really doing anything.")
        print("If only the weapons could speang, but the room feels patient.")
        input("Press Enter to continue...")
        return "armory"
    
# quick wrapper for the dragon fight so we can get a simple result string
def dragon_battle():
    global player_life

    # index 5 should be the dragon in enemy_types
    fight(5)   # this runs your teammate's battle() loop

    # when battle() finishes, check if we're still alive
    if player_life <= 0:
        return "player_dead"
    else:
        return "dragon_dead"


def dragon_room():
    clear_screen()

    # ===== ROOF INTRO – FAST / MEDIUM =====
    slow("\nYou push open the trapdoor and step out onto the roof.", 0.012)
    slow("Cold rain hits your face immediatly. The wind feels like needles.", 0.012)

    slow("Through the holes in the broken roof sections, water pours down everywhere.", 0.018)
    slow("Your breath fogs up in front of you as you move forwards.\n", 0.018)

    # ===== BUILDING HEAT – SLOW =====
    slow("But then... the further you walk, the warmer it gets.", 0.032)
    slow("A strange crackling sound fills the air, almost like burning coal.", 0.034)
    slow("You hear a low growl. Deep. Ancient. Not human.\n", 0.038)

    # little rumble effect (needs rumble() defined above)
    rumble()

    # ===== EYES REVEAL – VERY SLOW =====
    slow("Two huge eyes open in the darkness, glowing faint orange.", 0.055)
    slow("The whole roof trembles for a second.", 0.060)
    slow("You are face to face with real terror.\n", 0.060)

    # ===== PLAYER CHOICE =====
    choice = input("What you do? (fight / run back): ").strip().lower()

    # ===== FIGHT THE DRAGON =====
    if choice in ["fight", "attack", "hit", "fight dragon"]:
        slow("\nYou tighten your grip. No going back now.", 0.030)
        slow("The dragon rises, stretching its wings, lightning flashing behind it.\n", 0.030)

        # call your real battle system
        # enemy_types[5] should be the Dragon
        result = fight(5)

        if result:   # True = win
            slow("The rain cools the roof again as the beast goes still.\n", 0.030)
            slow("Behind the dragon you notice a chest overflowing with gold.", 0.028)
            slow("You grab whatever you can carry. The world shakes a bit. Something rumbles.\n", 0.030)
            slow("GAME OVER - YOU WIN!", 0.040)
            input("\nPress Enter to return to title screen...")
            return "end"
        else:        # False = lose
            slow("\nYour strength gives out. The dragon’s shadow covers everything.", 0.035)
            slow("The last thing you hear is its roar echoing across the ruined roof.\n", 0.040)
            slow("GAME OVER - YOU DIED.", 0.040)
            input("\nPress Enter to return to title screen...")
            return "end"

    # ===== RUN BACK TO ARMORY =====
    elif choice in ["run", "run back", "back", "escape"]:
        slow("\nYou dash back toward the trapdoor.", 0.020)
        slow("The warm air fades instantly as the cold rain hits again.", 0.020)
        slow("You rush down the stairs into the safety of the Armoury.", 0.022)
        input("\nPress Enter to continue...")
        return "armory"

    # ===== INVALID INPUT: STAY ON ROOF =====
    else:
        slow("\nYou freeze up for a sec. The dragon waits, smoke curling from its nose.", 0.030)
        slow("Come on, choose something real this time.", 0.030)
        input("\nPress Enter...")
        return "dragon_room"



main()