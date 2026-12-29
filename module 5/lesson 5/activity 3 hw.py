temperatures = []
for day in range(1, 8):
    temp = int(input(f"Enter temperature for Day {day}: "))
    temperatures.append(temp)

print("\nWeekly Temperatures:", temperatures)

average = sum(temperatures) / 7
hottest = max(temperatures)
coldest = min(temperatures)

print("Average Temperature:", average)
print("Hottest Day:", temperatures.index(hottest) + 1, hottest)
print("Coldest Day:", temperatures.index(coldest) + 1, coldest)
print("Temperature Range:", hottest - coldest)

print("\nWeekly Trend:")
for i in range(1, 7):
    if temperatures[i] > temperatures[i-1]:
        print(f"Day {i+1}: Temperature increased")
    elif temperatures[i] < temperatures[i-1]:
        print(f"Day {i+1}: Temperature decreased")
    else:
        print(f"Day {i+1}: Temperature unchanged")