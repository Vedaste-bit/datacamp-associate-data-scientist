#Exercise 1: Your Planning Profile I
student_name = "Amina Uwimana"
student_id = 220045
home_district = "Musanze"
district_area = 573.0
is_city = False
print(f"Student: {student_name}")
print(f"ID: {student_id}")
print(f"Home District: {home_district}")
print(f"District Area: {district_area} km2")
print(f"Urban District: {is_city}")

name1, pop1, area1 = "Remera", 42000, 380
name2, pop2, area2 = "Gikondo", 35500, 290
name3, pop3, area3 = "Nyamirambo", 61000, 450
dens1_ha = pop1 / area1
dens2_ha = pop2 / area2
dens3_ha = pop3 / area3
print(f"{'Neighbourhood':<14} {'Pop':>8} {'Area':>6} {'p/ha':>8}")
print("-" * 40)
print(f"{name1:<14} {pop1:>8,} {area1:>6} {dens1_ha:>8.1f}")
print(f"{name2:<14} {pop2:>8,} {area2:>6} {dens2_ha:>8.1f}")
print(f"{name3:<14} {pop3:>8,} {area3:>6} {dens3_ha:>8.1f}")



total_ha = 800
res_ha = total_ha * 0.40
green_ha = total_ha * 0.20
comm_ha = total_ha * 0.15
roads_ha = total_ha * 0.15
public_ha = total_ha * 0.10
print(f"{'Land Use':<15} {'ha':>8}")
print("=" * 25)
print(f"{'Residential':<15} {res_ha:>8.0f}")
print(f"{'Green Space':<15} {green_ha:>8.0f}")
print(f"{'Commercial':<15} {comm_ha:>8.0f}")
print(f"{'Roads':<15} {roads_ha:>8.0f}")
print(f"{'Public':<15} {public_ha:>8.0f}")
print("=" * 25)
print(f"{'Total':<15} {total_ha:>8.0f}")


base_pop = 385000
rate = 0.027
hh_size = 4.2
pop2030 = base_pop * (1 + rate) ** 5
pop2035 = base_pop * (1 + rate) ** 10
pop2040 = base_pop * (1 + rate) ** 15
pop2050 = base_pop * (1 + rate) ** 25
print("Rwamagana District Projections")
print("=" * 45)
print(f"2025: {base_pop:>10,} (base year)")
print(f"2030: {pop2030:>10,.0f} new houses: {(pop2030-base_pop)/hh_size:,.0f}")
print(f"2035: {pop2035:>10,.0f} new houses: {(pop2035-base_pop)/hh_size:,.0f}")
print(f"2040: {pop2040:>10,.0f} new houses: {(pop2040-base_pop)/hh_size:,.0f}")
print(f"2050: {pop2050:>10,.0f} new houses: {(pop2050-base_pop)/hh_size:,.0f}")

city1, pop1, area1, year1 = "Kigali", 1500000, 730, 1962
city2, pop2, area2, year2 = "Huye", 95000, 583, 1923
city3, pop3, area3, year3 = "Musanze", 150000, 573, 1921
dens1 = pop1 / area1
dens2 = pop2 / area2
dens3 = pop3 / area3
age1 = 2025 - year1
age2 = 2025 - year2
age3 = 2025 - year3
print(f"{'City':<10} {'Pop':>12} {'Density':>10} {'Age':>6}")
print("=" * 42)
print(f"{city1:<10} {pop1:>12,} {dens1:>10,.0f} {age1:>6}")
print(f"{city2:<10} {pop2:>12,} {dens2:>10,.0f} {age2:>6}")
print(f"{city3:<10} {pop3:>12,} {dens3:>10,.0f} {age3:>6}")