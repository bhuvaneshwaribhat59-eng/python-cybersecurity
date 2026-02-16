name =input("Name: ")
year =input("Birth year: ")

common = ["123", "1234", "@123", "2024", "786"]

for c in common:
    print(name + year + c)
    print(name.capitalize() + c)