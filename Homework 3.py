# ამოცანა 1 ----------------------------------

number = int(input("Enter your number: "))
factorial = 1

for i in range (1, number+1):
    factorial *= i

print("factorial is:", factorial)


# ამოცანა 2 ----------------------------------

number = int(input("Enter your number: "))
result = 1
for i in range (1, number+1):
    for j in range (1, number+1):
        result = i*j
        print(i, "X", j, "=", result)


# ამოცანა 3 ----------------------------------

price = 50
paid = 0
print("amount to be paid: ", price, "GEL")

while paid < price:
    money = int(input("Add money (5, 10, 20): "))

    if money not in [5, 10, 20]:
        print("Add correct amount!")
    else:
        paid += money
        remaining = price - paid
        if remaining > 0:
            print("Amount outstanding: ", remaining, "GEL")

change = paid - price
print("Your change: ", change, "GEL")