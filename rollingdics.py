import random

def rollig_dice():
    
    print("\nI'm rolling the dice between 1 and 6.types 'exit' to quit.")

    while True:
            user_input=input("Press the enter to roll the dics.Types 'exit' to quit.")


            if user_input.lower() == 'exit':
              print("Game stopped.")
              break
            
            random_number = random.randint(1, 6)
            

            if random_number == 6:
                print("you got a 6! You win!")
            elif random_number == 1:
                print("You lose! Try again.")
        
            else:
                print(f"You rolled a {random_number}. Keep going!")
            
       

rollig_dice()
        
     
