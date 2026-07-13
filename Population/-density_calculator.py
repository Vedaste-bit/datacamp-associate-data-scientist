#Population density calculator
population=int(input("Enter the population of the sector: "))
area=int(input("Enter thenarea of the sector in km^2: "))
density=population/area
print(f'Population density= {density:.3f} persons/ km^2')

#Road length Estimation
Road1=float(input("Enter lenth of road 1 (Km): "))
Road2=float(input('Enter the length of road 2 (Km): '))
Total_length=Road1+Road2
print(f'Total road length= {Total_length} Km ')

#Tree planting estimation 
trees=int(input("Enter number of trees planted: "))
survival_rate=float(input("Enter survival rate (%)"))
survival_trees=trees*(survival_rate/100)
print(f'Esmated surving trees= {survival_trees:.0f} ') 
