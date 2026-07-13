year_established=1962  #int
population_density=4826.3 #float
district_nname='Gasabo'  #str
has_master_plan=True    #bool

print(type(year_established))
print(type(population_density))
print(type(district_nname))
print(type(has_master_plan))

#Basic integer example
x=5
y=100
z=-3
print(x)
print(y)
print(z)
print(x+y) # arthmetic with integers


###Planning integers
number_of_sectors=12
population_counts=555000
year_established=1962

print('Sectors:',number_of_sectors)
print('Population:',population_counts)
print("type:",type(number_of_sectors))

##Float data type  they are decimals with point
x=3.14
y=0.5
z=-1.7
print(x)
print(y)
print(z)
print(x+y)
print(x*3)


#####Planning float
area_ha=245.5
annual_growth_rate=0.038
green_space_m2_pp=6.4
print("Area:",area_ha)
print('Growth Rate"',annual_growth_rate)
print("type:",type(green_space_m2_pp))
## String
#Basic string examples
greeting='Hello'
name='Alexis'
combined= greeting + " "+ name  # join with plus
print(combined)
print(len(combined))  ## number of characters it also include space
print(greeting.upper()) # Convert upper case

## Planning strings
city_name='Kigali'
zone_type="Residental"
status='Under Review'
print("City:",city_name)
print("Zone:",zone_type)
print("Type",type(city_name))

## Basic boolean examples
is_raining=True
is_sunny=False
print(is_raining)
print(is_sunny)
print(not is_raining)  #not reverse  True-> False

##Boolean from comparizon
area=250
print(area>100)
print(area<100)
print(area==250)

