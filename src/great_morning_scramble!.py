# Hunt down the key, unlock the door, and make your grand escape before your boss adds you to their “strongly worded email” list.
# Write a text-based Python game that helps the player search for their key, 
# make decisions, and ultimately escape their house before it’s too late!

#Your keyring starts off as an empty array
key_ring = []


def game(key_ring):
    print("You are currently in the living room. Where would you like to search.")
    while True:
        decision = input("Press 1 for the key bowl. Press 2 to search under the sofa. Press 3 to check your back pocket, Press 4 to unlock the front door: ")

        if not decision.isdigit():
            print ("Invalid choice, please type 1, 2, 3, or 4")
            continue

        decision = int(decision)    

        if decision == 1:
            print("You flipped the key bowl upside down and emptied out its contents. However, the house key was nowhere to be found.")
            
        elif decision == 2:
            print("You searched under the sofa and noticed last weeks Newspaper, but alas... no house key.")
            
        elif decision == 3:
            print("You fumbled around and checked the backpocket of your jeans. Hurray, to you're absolute relief, you've found the house key!")
            key_ring.append("House_key")

        elif decision == 4:
            for key in key_ring:
                if key == "House_key":
                    print("Congratulations!! You've unlocked the front door and you're finally on you're way to work!")
                    break
            else:
                print("The door remains locked. It appears you've still not located the key to the front door, keep searching!")

        else:
            print("Invalid choice, please type 1, 2, 3, or 4")

        

game(key_ring)