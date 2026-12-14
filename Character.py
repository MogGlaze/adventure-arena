class Character:

    ## Construct for all attributes
    def __init__(self,name,role,attack_power):
        self.name = name
        self.role = role
        self.attack_power = attack_power
        self.health = 100
        self.potion =2 
    ## Displays the character Stats
    def show_info(self):
        print(f"{self.name}| {self.role}| Health {self.health}/100 | Attack {self.attack_power} | Potions {self.potion}")
    ### Sets the target and attacker
    def attack(self,target):
        
        if(target.health <= 0 or self.health <= 0):
            print("Error someone has died already")
        else:
         target.health -= self.attack_power
        
        print(f"{self.name} is attacking {target.name} for {self.attack_power} attack power, and now has Health:{target.health} / 100")

        if target.health <= 0:
            target.health = 0
            print(f"{target.name} was eliminated")

    ### Character uses potion
    def use_potion(self):
        ##Fails if user is dead
        if(self.health <= 0):
            print("Your dead")
            
        
        elif(self.potion > 0 and self.health < 100):
            self.potion -= 1
            self.health += 25
            print(f"You gained 25 Hp and now have {self.health} HP")
            ### User is maxed health
            if self.health > 100:
                self.health = 100
                print(" you hit 100: max health")
        else:
            print("you have maxed hp or no potions")
        
        print(f"{self.name} has {self.potion} potions left")
        
        

    ### Trains the character
    def train(self):
        if(self.health <= 0):
            print("You need to rest!!")
        
        self.attack_power += 5
        
        if(self.attack_power > 50):
            self.attack_power = 50
        
        print(f"{self.name} new attack power is {self.attack_power}")
    ### The character gains hp and rests
    def rest(self):
        self.health += 30
        if(self.health > 100):
            self.health = 100
        
        print(f"{self.name} now have {self.health} HP ")
    ### The character changes their name
    def change_name(self):
        new_name = input("whats your new name?: ")
        new_name = new_name.strip()
        if(new_name == ""):
            print("Thats not a name!")
        
        self.name = new_name
        print(f"new name is {self.name}")
    ## Character changes their role
    def change_role(self):
        new_role = input("Mage,Warrior, or archer: ").lower()
        new_role = new_role.strip()
        
        if(new_role == "mage" or new_role =="warrior" or new_role == "archer"):
            self.role = new_role
            print(f"{self.name} new role is {self.new_role}")
        else:
            print("That isnt a role!")
    
    ### Changes the attack power for the character
    def change_attack_power(self):
        new_power = int(input("New attack power: "))
        if(new_power >= 1 and new_power <= 50):
            self.attack_power = new_power
            print(f"{self.name} new attack power is {self.attack_power}")
        
        else:
            print("Not an attack power!")
