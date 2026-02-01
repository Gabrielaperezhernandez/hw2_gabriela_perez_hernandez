try:
    gross = float(input("Enter the gross salary: "))
    children = int(input("Enter the number of children: "))

    if gross < 1000:
        print(gross*0.9)
    elif gross < 2000:
        print(gross*0.88)
    elif gross < 4000:
        print(gross*0.86)
    elif gross > 4000:
        print(gross*0.82)
    elif gross < 2000 and children > 0:
        print(gross*(0.88-(children*0.01)))
    elif 4000 > gross > 2000 and children > 0:
        print(gross*(0.86-(children*0.005)))
    elif gross > 4000 and children > 0:
        print(gross*(0.82-(children*0.005)))

except ValueError:
    print("Error: Please enter valid numbers for salary and children.")
