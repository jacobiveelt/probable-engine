# class Warrior:

#     def __init__(self, name , health):
#         self.name = name 
#         self.health = health

#     def attack(self):
#         self.attacks = {"Jab"}
#         print(self.attacks)

# orgil = Warrior("Orgil", 100)

# class Mage:

#     def __init__(self, name , health):
#         self.name = name 
#         self.health = health

#     def attack(self):
#         self.attacks = {"Jab"}
#         print(self.attacks)

# class Hunter:

#     def __init__(self, name , health):
#         self.name = name 
#         self.health = health
    
#     def attack(self):
#         self.attacks = {"Jab"}
#         print(self.attacks)

# class Druid:

#     def __init__(self, name , health):
#         self.name = name 
#         self.health = health
    
#     def attack(self):
#         self.attacks = {"Jab"}
#         print(self.attacks)



# orgil.attack()




class Character:
    def __init__(self, name , health):
        self.name = name 
        self.health = health 

    def sleep(self):
        self.health += 10
test = Character("Orgil",1)

class Warrior(Character):
    def attack(self):
        print("Draws His Sword!")

himmel = Warrior("Himmel", 100)

class Mage(Character):
    def attack(self):
        print("Splashes POISON Potion!")
fern = Mage("Fern", 80)

class Hunter(Character):
    def attack(self):
        print("Sets Trap!")
stark = Hunter("Stark", 100)

class Druid(Character):
    def attack(self):
        print("Heals everyone!")
frerien = Druid("Frerien", 1)


test.sleep(self) 