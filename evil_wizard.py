import random

# Base Character class
class Character:
    def __init__(self, name, health, attack_power):
        self.name = name
        self.health = health
        self.attack_power = attack_power
        self.max_health = health  

    def attack(self, opponent):
        if hasattr(opponent, "evading") and opponent.evading:
            print(f"{opponent.name} evades the attack!")
            opponent.evading = False
            return

        damage = random.randint(self.attack_power - 5, self.attack_power + 5)
        opponent.health -= damage
        opponent.health = max(opponent.health, 0)
        
        print(f"{self.name} attacks {opponent.name} for {damage} damage!")

        if opponent.health <= 0:
            print(f"{opponent.name} has been defeated!")


    def display_stats(self):
        print(f"{self.name}'s Stats - Health: {self.health}/{self.max_health}, Attack Power: {self.attack_power}")

# Warrior class (inherits from Character)
class Warrior(Character):
    def __init__(self, name):
        super().__init__(name, health=140, attack_power=25)
    
    def might_strike(self, opponent):
        damage = self.attack_power + 10
        opponent.health -= damage
        opponent.health = max(opponent.health, 0)
        print(f'{self.name} uses Power Strike for {damage} damage')

    def divine_favor(self):
        heal_amount = 40
        self.health = min(self.health + heal_amount, self.max_health)
        print(f'{self.name} uses Divine Favor and heals {heal_amount} health')

# Mage class (inherits from Character)
class Mage(Character):
    def __init__(self, name):
        super().__init__(name, health=100, attack_power=35)
        
    def ice_lance(self, opponent):
        damage = self.attack_power + 20
        opponent.health -= damage
        opponent.health = max(opponent.health, 0)
        print(f'{self.name} uses Ice Lance for {damage} damage')
        
    def fire_rage(self, opponent):
        damage = self.attack_power + 30
        opponent.health -= damage
        opponent.health = max(opponent.health, 0)
        print(f'{self.name} uses Fire Rage for {damage} damage')
        
# Rouge class (inherits from Character)
class Rogue(Character):
    def __init__(self, name):
        super().__init__(name, health=80, attack_power=45)
        self.evading = False
        
    def quick_strike(self, opponent):
        damage = self.attack_power + 10
        opponent.health -= damage
        opponent.health = max(opponent.health, 0)
        print(f'{self.name} uses Quick Strike for {damage} damage')
        
    def shadow_walk(self):
        self.evading = True
        print(f'{self.name} uses Shadow Walk and is prepared to evade the next attack')

# Palladin class (inherits from Character)
class Paladin(Character):
    def __init__(self, name):
        super().__init__(name, health=150, attack_power=15)
        


    def lumiere_strike(self, opponent):
        damage = self.attack_power + 10
        opponent.health -= damage
        opponent.health = max(opponent.health, 0)
        print(f'{self.name} uses Lumiere Strike for {damage} damage')
        

# EvilWizard class (inherits from Character)
class EvilWizard(Character):
    def __init__(self, name):
        super().__init__(name, health=150, attack_power=15)

    def regenerate(self):
        self.health = min(self.health + 5, self.max_health)
        print(f"{self.name} regenerates 5 health! Current health: {self.health}")

# Create Archer class

# Create Paladin class 

def create_character():
    print("Choose your character class:")
    print("1. Warrior")
    print("2. Mage")
    print("3. Rogue") 
    print("4. Paladin")  

    class_choice = input("Enter the number of your class choice: ")
    name = input("Enter your character's name: ")

    if class_choice == '1':
        return Warrior(name)
    elif class_choice == '2':
        return Mage(name)
    elif class_choice == '3':
        return Rogue(name)
    elif class_choice == '4':
        return Paladin(name)
    else:
        print("Invalid choice. Defaulting to Warrior.")
        return Warrior(name)

def battle(player, wizard):
    while wizard.health > 0 and player.health > 0:
        print(f"\n⚔️  {player.name}: {player.health}/{player.max_health} HP | "
        f"{wizard.name}: {wizard.health}/{wizard.max_health} HP")

        print("\n--- Your Turn ---")
        print("1. Attack")
        print("2. Use Special Ability")
        print("3. Heal")
        print("4. View Stats")

        choice = input("Choose an action: ")

        if choice == '1':
            player.attack(wizard)
        elif choice == '2':
            if isinstance(player, Warrior):
                print('1. Might Strike')
                print('2. Divine Favor')
                ability = input("Choose ability: ")
                
                if ability == '1':
                    player.might_strike(wizard)
                elif ability == '2':
                    player.divine_favor()
                    
            elif isinstance(player, Mage):
                print("1. Ice Lance")
                print("2. Fire Rage")
                ability = input("Choose ability: ")

                if ability == '1':
                    player.ice_lance(wizard)
                elif ability == '2':
                    player.fire_rage(wizard)

            elif isinstance(player, Rogue):
                print("1. Quick Strike")
                print("2. Shadow Walk")
                ability = input("Choose ability: ")

                if ability == '1':
                    player.quick_strike(wizard)
                elif ability == '2':
                    player.shadow_walk()

            elif isinstance(player, Paladin):
                print("1. Lumiere Strike")
                print("2. Healing Light")
                ability = input("Choose ability: ")

                if ability == '1':
                    player.lumiere_strike(wizard)
                elif ability == '2':
                    player.healing_light()
                    
        elif choice == '3':
            if hasattr(player, "divine_favor"):
                player.divine_favor()
            elif hasattr(player, "healing_light"):
                player.healing_light()
            else:
                print("This character cannot heal.")


        elif choice == '4':
            player.display_stats()
        else:
            print("Invalid choice. Try again.")

        if wizard.health > 0:
            wizard.regenerate()
            wizard.attack(player)

        if player.health <= 0:
            print(f"{player.name} has been defeated!")
            break

    if wizard.health <= 0:
        print(f"The wizard {wizard.name} has been defeated by {player.name}!")

def main():
    player = create_character()
    wizard = EvilWizard("The Dark Wizard")
    battle(player, wizard)

if __name__ == "__main__":
    main()