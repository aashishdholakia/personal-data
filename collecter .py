print("Welcome to the Personal Data Collector!")
name = input("Enter your name: ")
age = int(input("Enter your age: "))
height = float(input("Enter your height in meters: "))
fav_num = int(input("Enter your favourite number: "))

birth_year = 2026 - age
whole_height = int(height)

print("\n--- Your Details ---")
print("Name:", name, "| Type:", type(name), "| ID:", id(name))
print("Age:", age, "| Type:", type(age), "| ID:", id(age))
print("Height:", height, "| Type:", type(height), "| ID:", id(height))
print("Favourite Number:", fav_num, "| Type:", type(fav_num), "| ID:", id(fav_num))

print("\nApproximate birth year:", birth_year)
print("Height converted from float to int:", whole_height)
print("Thank you! Goodbye.")