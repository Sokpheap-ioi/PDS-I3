def electricity_bill(kwh):
    bill = 0
    if kwh <= 50:
        bill = kwh * 480
    elif kwh <= 200:
        bill = (50 * 480) + ((kwh - 50) * 610)
    elif kwh >= 200:
        bill = (50 * 480) + (150 * 610) + ((kwh - 200) * 730)
    bill = bill + 2000
    bill = bill * 1.10
    return round(bill)
print("kWh\tBill (Riel)\tUSD")

for kwh in [0, 35, 50, 120, 200, 350]:
    bill = electricity_bill(kwh)
    usd = bill / 4100
    print(f"{kwh}\t{bill:,}\t\t${usd:.2f}")
kwh = int(input("Enter your kWh: "))
bill = electricity_bill(kwh)
if bill == None:
    print("Invalid input")
    
else:
    usd = bill / 4100
    print(f"Bill = {bill:,} riel")
    print(f"USD = ${usd:.2f}")
