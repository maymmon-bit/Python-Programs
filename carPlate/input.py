import re

pattern = r'^[A-Z]{2}[0-9]{2}[A-Z]{3}$'

with open("carPlate/input.txt", "r") as infile,open("carPlate/outputFile.txt", "w") as outfile:
    for line in infile:
        plate = line.strip()
        
        if re.match(pattern,plate):
            result = f"{plate} - Valid\n"
        else:
            result = f"{plate} - Invalid\n"
        
        outfile.write(result)

print("Checking completed.See outputFile.txt.")
