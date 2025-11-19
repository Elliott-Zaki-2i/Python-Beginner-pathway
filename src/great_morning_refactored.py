# Hunt down the key, unlock the door, and make your grand escape before your boss adds you to their “strongly worded email” list.
# Write a text-based Python game that helps the player search for their key, 
# make decisions, and ultimately escape their house before it’s too late!

def search_key_bowl():
    messages = ["You flipped the key bowl upside down and emptied its contents.📦",
                "However, the front door key was nowhere to be found.",
                "You return to the centre of the living room."]
    return "\n".join(messages)

def search_sofa():
    messages = ["You searched under the sofa and noticed last1 weeks Newspaper.🗞️",
                "To your dismay, the front door key was still missing.",
                "You return to the centre of the living room."]
    return "\n".join(messages)

def search_back_pocket(key_ring):
    key_ring.append("Front_Door_Key")
    messages = ["You fumbled around and checked the backpocket of your jeans.👖",
                "Hurray, to you're absolute relief, you've found the key to the front door!"
                "You return to the centre of the living room."]
    return "\n".join(messages)

def unlock_front_door(key_ring):
    if "Front_Door_Key" in key_ring:
        return True, "Congratulations!! You've unlocked the front door and you're finally on your way to work! 🚌🧑‍💻"
    else:
        return False, "The door remains locked. It appears you've still not located the key to the front door, keep searching!"

def user_choice():
    print("Press 1 To search the key bowl.")
    print("Press 2 To search under the sofa.")
    print("Press 3 To check the back pocket of your trousers.")
    print("Press 4 To try and unlock the front door.\n")

# .strip() removes any empty spaces. 
    user_input = input("User selects the following option: ").strip()
    if user_input.isdigit():
        return int(user_input)
    else:
        return None
    
def validation_error_message():
    print("\nInvalid choice, please type 1, 2, 3, or 4\n")
    

def game():
    key_ring = []
    while True:
        choice = user_choice()

        if choice == 1:
            search_key_bowl()
        elif choice == 2:
            search_sofa()
        elif choice == 3:
            search_back_pocket(key_ring)
        elif choice == 4:
            unlock_front_door(key_ring)
            break
        else:
            validation_error_message()

if __name__ == "__main__":
    game()