#f"{value:.2f}" # 2 decimal places
#f"{value:,}" # comma separator
#f"{value:.1%}" # percentage
population=312457334
area_km2=167.523
growth_rate=0.0342
print(f'population: {population:,}')
print(f'Area: {area_km2:.2f}  km2')
print(f'Growth rate: {growth_rate:.1%}')
print(f'population scientific: {population:.2e}')