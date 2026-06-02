# Create and error handling function
# Author: Caleb Beaumont
# Date: 13 May 2026
# Version 3

'''# Code that tests that a valid number is entered (V1)
done = False # Boolean variable set to False
# While loop that runs until a valid nr is entered
while not done:
    num = int(input("Please enter your number: "))
    done = True
    
print(f"The number you entered is {num}.")'''

# Code that tests that a valid number is entered (V2)
# Create a function to call every time I ask the user
# for a number. A function is a chunk of code that does something.
# I can use a function over and over. To use a function
# I 'call' it by writing out its name.
'''def test_int_num():
    done = False
    while not done:
        try: # This tries for a valid input
            num = int(input("Please enter your number: "))
            done = True
            
        except ValueError:
            print("That is not a valid integer.")
            
    return(num)
    
    # Main routine
    num_1 = test_int_num()
    print(f"You entered {num_1} as your first number.")
    
    num_2 = test_int_num()
    print(f"You entered {num_2} as your second number.")
    
#division 
divide = num_1 / num_2
print(f"{num_1} divided by {num_2} is equal to {divide}.")
print() # one way of creating a line break'''

# version 3. Refining my code. Making it more pythonic.
# This will result in being able to change the question in the function.
def test_int_num(question): # 'question' is a placeholder
    done = False
    while not done:
         print(question)
         try: # tries valid input
            num = int(input())
            done = True 
    
         except ValueError:
            print("That is not a valid number.")
    
    return(num)

# Main routine
num_1 = test_int_num("Please enter your first number:")
print(f"You entered {num_1}.")

num_2 = test_int_num("Please enter your second number:")
print(f"You entered {num_2}.\n")

num_3 = test_int_num("Please enter your third number:")
print(f"You entered {num_3}.\n")


sum = num_1 + num_2 + num_3
print(f"\nNumbers added together is {sum}")


multiply = num_1 * num_2 * num_3
print(f"Numbers multiplied together is {multiply}")

# Division
divide = num_1 / num_2 / num_3
print(f"{num_1} Divided by {num_2} divided by {num_3} is {divide}")
