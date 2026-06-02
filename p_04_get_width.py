def num_check(question):






   error = "Please enter a number more than zero/n"
   while True:


       try:
           response = float(input(question))


           if response > 0:
               return response
           else:
               print(error)
              


       except ValueError:
           print(error)




keep_going = ""
while keep_going == "":


   length = float(input("enter the length of the area: "))
   width = float(input("enter the width of the area: "))
   cost_per_m = float(input("enter the cost of the fencing per metre: "))


   permiter=2*(width+length)
   total_cost=permiter * cost_per_m
  
   print(f"\nThe permiter is {permiter} m.")
   print(f"The total cost of the fencing is ${total_cost:.2f}\n")
        
   again=input("Do you want another calculation (yes/no): ")
   if again != "yes": 
       print("Thank you for using the fencing cost calculator!")
       break
