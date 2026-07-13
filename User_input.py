#User input allows a program to receive information directly from the user while the program os running.
#we just use input() function
#General syntax
#name=input('Enter your name:')
#Basic user input example
Student_name=input('Enter your name:')
print(f'Welcome {Student_name} to python programming!')

#Exampe2
age=input("Enter your age:")
print(f'Im {age} years old,how about you?')
## Converting user input into numbers
population=int(input("Enter the population:"))
print(f'the population is {population}')
##Float input example 
area=float(input("Enter the land in km^2: "))
print(f"The area is {area} km^2.")
