#F string displaays reslts clearly
#An f-string lets you mix text and variable values in one print() statement.
#Put the letter f before the quote marks, then put variable names inside
#curly brackets { }.
#f"text {Variable} more text"
#Without F-sting harder to read
city="Kicukiro"
population=312000
print("District:" +city +",Population:" + str(population))
print(f"City:{city}")
print(f"population:{population}")
print(f"{city} has {population} People.")