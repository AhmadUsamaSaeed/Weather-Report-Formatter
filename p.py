# ### 💡 10. **Weather Report Formatter**

# Take a list of temperatures for the week and print:

# * Highest temperature
# * Lowest temperature
# * Average temperature

# *(Concepts: Lists, Math, Functions)*

# ---
# 💡 Weather Report Formatter

# Step 1: Take temperatures for the week (as input)
temps = []

print("🌡️ Enter temperatures for 7 days:")

for i in range(1, 8):
    while True:
        try:
            temp = float(input(f"Day {i} temperature (°C): "))
            temps.append(temp)
            break
        except ValueError:
            print("❌ Please enter a valid number.")

# Step 2: Calculate statistics
highest = max(temps)
lowest = min(temps)
average = sum(temps) / len(temps)

# Step 3: Print formatted report
print("\n📊 Weekly Weather Report")
print("--------------------------")
print(f"Highest Temperature : {highest}°C")
print(f"Lowest Temperature  : {lowest}°C")
print(f"Average Temperature : {average:.2f}°C")
