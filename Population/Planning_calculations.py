# Step 1: basic formula
population = 371428
area_km2 = 97.7
density = population / area_km2
print(f"Density: {density:.0f} people/km2")

#Planners allocate land according to standards for each use type
# A simple zone: calculate each land-use area
total_ha = 500.0
residential_pct = 0.45
green_space_pct = 0.20
roads_pct = 0.15
residential_ha = total_ha * residential_pct
green_ha = total_ha * green_space_pct
roads_ha = total_ha * roads_pct
print(f"Residential: {residential_ha:.0f} ha")
print(f"Green space: {green_ha:.0f} ha")
print(f"Roads: {roads_ha:.0f} ha")



#Planners need to know how many people will live in an area in the future
# Step 1: simple one-step projection
current_pop = 100000
rate = 0.038 # 3.8% growth
years = 5
future_pop = current_pop * (1 + rate) ** years
print(f"Now: {current_pop:,}")
print(f"In {years} years: {future_pop:,.0f}")


# Step 2: Kigali 2025 -> 2040
current_pop = 1_500_000
rate = 0.038
years = 2040 - 2025
future_pop = current_pop * (1 + rate) ** years
increase = future_pop - current_pop
print(f"2025: {current_pop:,}")
print(f"2040: {future_pop:,.0f}")
print(f"Increase: {increase:,.0f}")
#The WHO recommends at least 9 m2 of green space per person.

# Step 1: basic calculation
green_m2 = 420000 # total green space
population = 85000
green_pp = green_m2 / population
print(f"Green per person: {green_pp:.1f} m2")


# Step 2: check against WHO standard
WHO_STANDARD = 9.0
neighbourhood = "Kimironko"
green_pp = 420000 / 85000
meets_standard = green_pp >= WHO_STANDARD
print(f"Neighbourhood: {neighbourhood}")
print(f"Per person: {green_pp:.1f} m2")
print(f"WHO standard: {WHO_STANDARD} m2")
print(f"Meets WHO: {meets_standard}")


#Planners regularly convert between units in different datasets.
# Area conversions
area_ha = 350.5
area_km2 = area_ha / 100
area_m2 = area_ha * 10000
print(f"{area_ha} ha = {area_km2:.2f} km2")
print(f"{area_ha} ha = {area_m2:,.0f} m2")


# Density and distance conversions
density_km2 = 4826.3
density_ha = density_km2 / 100
print(f"{density_km2:.1f} people/km2 = {density_ha:.1f} people/ha")
distance_km = 15.3
distance_m = distance_km * 1000
print(f"{distance_km} km = {distance_m:,.0f} m")
