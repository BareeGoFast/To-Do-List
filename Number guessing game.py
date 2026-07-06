import random
print("=== Number Guessing Game ===")

def number_guess():
    number_of_guess = 0
    print("=== Choose Diffuculty Level ===")
    diffuculty = input("Choose your diffuclty(Easy/Medium/Hard):").lower()
          
    if diffuculty == "easy":
       computer_number = random.randint(1,101)
       while True:
             try:
                user_guess = int(input("Guess number(10000 to quit):"))
             except:    
                print("Invalid choice!")
                continue
             if user_guess == 10000:
                print(f"No. of guess = {number_of_guess} before you gave up.")
                return("== Exited Game ==")
                break     
             
             if user_guess == computer_number:
                print(f"{user_guess} = {computer_number}\n")
                number_of_guess = number_of_guess + 1
                print(f"== It took {number_of_guess} tries ==")
                return "=== You guessed correctly ==="
             if user_guess > computer_number:
                print(f"== {user_guess} is high ==\n")
                number_of_guess = number_of_guess + 1
                continue
             if user_guess < computer_number:
                print(f"== {user_guess} is low ==\n")
                number_of_guess = number_of_guess + 1
                continue
             else: 
                print("Invalid!")
                continue    
    if diffuculty == "medium":
       computer_number = random.randint(1,501)
       while True:
             try:
                user_guess = int(input("Guess number(10000 to quit):"))
             except:    
                print("Invalid choice!")
                continue
             if user_guess == 10000:
                print(f"No. of guess = {number_of_guess} before you gave up.")
                return("== Exited Game ==")
                break     
             
             if user_guess == computer_number:
                print(f"{user_guess} = {computer_number}\n")
                number_of_guess = number_of_guess + 1
                print(f"== It took {number_of_guess} tries ==")
                return "=== You guessed correctly ==="
             if user_guess > computer_number:
                print(f"== {user_guess} is high ==\n")
                number_of_guess = number_of_guess + 1
                continue
             if user_guess < computer_number:
                print(f"== {user_guess} is low ==\n")
                number_of_guess = number_of_guess + 1
                continue
             else: 
                print("Invalid!")
                continue    
    if diffuculty == "hard":
       computer_number = random.randint(1,1001)
       while True:
             try:
                user_guess = int(input("Guess number(10000 to quit):"))
             except:    
                print("Invalid choice!")
                continue
             if user_guess == 10000:
                print(f"No. of guess = {number_of_guess} before you gave up.")
                return("== Exited Game ==")
                break     
             
             if user_guess == computer_number:
                print(f"{user_guess} = {computer_number}\n")
                number_of_guess = number_of_guess + 1
                print(f"== It took {number_of_guess} tries ==")
                return "=== You guessed correctly ==="
             if user_guess > computer_number:
                print(f"== {user_guess} is high ==\n")
                number_of_guess = number_of_guess + 1
                continue
             if user_guess < computer_number:
                print(f"== {user_guess} is low ==\n")
                number_of_guess = number_of_guess + 1
                continue
             else: 
                print("Invalid!")
                continue                  


print(number_guess())

