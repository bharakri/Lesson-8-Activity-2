units = int(input("Enter in slab in units: "))

if units<=50:
    rate = 2.6
    one_price = 25
elif units <= 100 and units > 50:
    rate = 3.25
    one_price = 35
elif units <= 200 and units > 100:
    rate = 5.26
    one_price = 45
else:
    rate = 8.45
    one_price = 75

print(units*rate + one_price)
