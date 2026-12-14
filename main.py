from Character import Character

nova = Character("Nova", "warrior", 20)
ember = Character("Ember", "mage", 25)
ash = Character("Ash", "archer", 15)

characters = [nova, ember, ash]

choice = 1

while(choice !=7):
    print("1. View all characters")
    print("2. Attack another character")
    print("3. Use a potion")
    print("4. Train a character")
    print("5. Rest a character")
    print("6. Edit a character's profile")
    print("7. Exit")
    
    choice = int(input("Choice: "))
    
    if(choice == 1):
        for i in characters:
            i.show_info()
    ### Sets the option list for attacking with a specifica attacker and target
    elif choice == 2:
        print("1. Nova")
        print("2. Ember")
        print("3. Ash")
        attacker = int(input("Choose your attacker option:"))
        target = int(input("choose your target!"))
        ### Makes sure the target and attacker arent the same
        if(target == attacker):
            print("These cannot be the same!")
        
        elif(target > 3 or target < 1 or attacker > 3 or attacker < 1):
            print("Not an elgibile option")
        else:
            characters[attacker - 1].attack(characters[target - 1])
    ### Uses a potion for a specific fighter
    elif choice == 3:
        print("1. Nova")
        print("2. Ember")
        print("3. Ash")
        potion_user = int(input("Who is using a potion?: "))
        if(potion_user > 3 or potion_user < 1):
            print("Error")
        else:
            characters[potion_user - 1].use_potion()  
    
    ## Trains a specific character
    elif choice == 4:
        print("1. Nova")
        print("2. Ember")
        print("3. Ash")
        train_user = int(input("Who is getting trained?: "))
        if(train_user > 3 or train_user < 1):
            print("Error")
        else:
            characters[train_user -1].train()
    
    ## Rests a specific character
    elif choice == 5:
         print("1. Nova")
         print("2. Ember")
         print("3. Ash")
         rest_user = int(input("Who is resting?: "))
         if(rest_user > 3 or rest_user < 1):
             print("Error")
         else:
            characters[rest_user - 1].rest()
    
    ### Edits character attributes
    elif choice == 6:
        print("1. Nova")
        print("2. Ember")
        print("3. Ash")
        edit_user = int(input("who are we choosing to edit?: "))
        if(edit_user > 3 or edit_user < 1):
            print("Error")
        else:
            
            ### Creates a list for what type of edit this character is receiving!
            print("1.Change name")
            print("2. Change Role")
            print("3. Change attack power")
            print("4. Return to main menu")
            edit = int(input("What do you want to edit: "))
            
            if(edit == 1):
                characters[edit_user - 1].change_name()
            elif(edit == 2):
                characters[edit_user - 1].change_role()
            elif(edit == 3):
                characters[edit_user - 1].change_attack_power()
            elif(edit == 4):
                print("Goodbye")
            else:
                print("That wasnt an option")
                
    ## Exits the game with a goodbye message
    elif(choice == 7):
        print("GOODBYE!")
        
    ### Returns a print if none of the options were selected!
    else:
        print("Not a valid option")
        
    
    
            
        
        
        
        
        
            

        
    
    
    














# nova = Character("Nova", "warrior", 20)
# ember = Character("Ember", "mage", 25)
# ash = Character("Ash", "archer", 15)

# characters = [nova, ember, ash]

# nova.attack(ember)

# ember.use_potion()

# ### Ember attacks Ash 4 times to eliminate
# ember.attack(ash)
# ember.attack(ash)
# ember.attack(ash)
# ember.attack(ash)

# ## Ash cannot use potion but can rest
# ash.use_potion()
# ash.rest()
# ## Nova changes her power but hits the 50 limit after training,
# nova.change_attack_power()
# nova.train()

# ember.attack(nova)

# nova.change_name()
# nova.change_role()

# nova.show_info()
