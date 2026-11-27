bottles = int(input("Enter number of bottles: "))
material = float(input("Material per bottle (grams): "))

total = bottles * material
kg = total / 1000

print("Total raw material:", kg, "KG")