#password list check
password = "summer"

with open ("seasons.txt", "r")as file:
    for line in file:
        guess = line.strip()

        if guess == password:
            print("password found:",guess)
            break