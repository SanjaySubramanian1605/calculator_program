num_1 = float(input("Enter the num 1: "))
num_2 = float(input("Enter the num 2: "))
operator = input("Enter operator (+, -, *, /): ")

if operator == "+":
   rst = num_1+num_2
   print(f'Result = {rst}' )
elif operator  == "-":
   rst = num_1 - num_2
   print(f'Result = {rst}' )
elif operator == "*":
   rst = num_1 * num_2
   print(f'Result = {rst}' )
elif operator == "/":
    if num_2 == 0:
        print("Error: Division by zero is not allowed")
    else:
       rst = num_1 / num_2
       print(f'Result = {rst}' )
else:
   print("invalid operator")
  

   