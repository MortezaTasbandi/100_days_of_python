print("Welcome to the tip calculator!")
total_bill = float(input("What was the total bill? $"))
tip_percent = int(input("How much tip would you like to give? 10, 12, or 15?"))
people_number = int(input("How many people to split the bill?"))
total_bill += (tip_percent / 100)*total_bill
calculated_share = round(total_bill / people_number , 2)
print(f"Each person should pay: ${calculated_share}")