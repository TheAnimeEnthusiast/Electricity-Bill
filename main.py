#Write a program to calculate the electricity bill. The bill is calculated by checking the number of units consumed. 
# Suppose the user is consuming less than 50 units. The per-unit cost will be 2.60, and the tax on that bill will be 25. 
# If a user is consuming more than 50 but less than 100. Then the per-unit cost will be 3.25, and the tax on that bill will be 35. 
# If the user is coming more than 100 and less than 200. 
# Then the per-unit cost will be 5.26, and the tax will be 45. 
# And above 200, the cost of the unit is 8.45, and the tax is 75.

condition = float(input("How much electricity are you using?"))
    
if condition < 50:
        print(f"The cost of one unit for you will be 2.60, with a taxt of 25, meaning your final price is {(condition * 2.60) + 25}")
        
elif condition > 50 and condition <= 100:
        print(f"The cost of one unit for you will be 3.25, with a taxt of 35, meaning your final price is {(condition * 3.25) + 35}")

elif condition > 100 and condition < 200:
        print(f"The cost of one unit for you will be 5.26, with a taxt of 45, meaning your final price is {(condition * 5.26) + 45}")

else:
        print(f"The cost of one unit for you will be 8.45, with a taxt of 75, meaning your final price is {(condition * 8.45) + 75}")



