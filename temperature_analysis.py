temperatures = [28, 32, 35, 29, 31, 27, 30]
highest = temperatures[0]
lowest = temperatures[0]
count = 0
for i in temperatures:
    if i > highest:
        highest = i
    if i < lowest:
        lowest = i
    if i <= 30:
        continue
    count += 1
print(f"Highest Temperature: {highest}°C")
print(f"Lowest Temperature: {lowest}°C")
print(f"Hot Days (>30°C): {count}")