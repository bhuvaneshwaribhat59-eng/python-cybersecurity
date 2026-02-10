# log file analysis 
with open("Android_2k.log", "r") as file:
     for line in file:
        if "2227" in line:
            print(line)