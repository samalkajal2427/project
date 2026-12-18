units = int(input("Enter the number of units consumed: "))
bill = 0

if units <= 100:
    bill = units * 2
elif units <= 200:
    bill = (units - 100) * 3
else:
    bill = (units - 200) * 5

print(f"The total bill is : rs.{bill}")