#String to a number (common when reading data from files)
area_text='250'
area_int=int(area_text)
area_float=float(area_text)
print("String:",area_text,'->integer:',area_text,'->float:',area_float)

##Number to string 
population=312000
pop_string=str(population)
print("Number:",population,"->String",pop_string)

###Another type of casting
#Float to integer (drop a decimal part)
density=4826.7
print("Float:",density)
print("Integer:",int(density))

print("String:",str(density))
print("Round():",round(density))