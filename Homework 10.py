# ამოცანა 1 ----------------------------------
 
input = [(1, 3), (4, 2), (2, 5)]

output = sorted(input, key=lambda x: x[1])

print(output)


# ამოცანა 2 ----------------------------------

def divide_numbers():
    try:
        number1 = int(input("Enter number 1: "))
        number2 = int(input("Enter number 2: "))

        result = number1 / number2
        return result

    except ValueError:
        print("Please enter numbers.")

    except ZeroDivisionError:
        print("Division by 0 is not possible.")


print(divide_numbers())


# ამოცანა 3 ----------------------------------

from functools import reduce

products = [
    {"name": "Laptop", "price": 1200},
    {"name": "Mouse", "price": 15},
    {"name": "Keyboard", "price": 25},
    {"name": "Monitor", "price": 150},
    {"name": "Power", "price": 100},
    {"name": "Pad", "price": 10},
]

price = list(filter(lambda p: p["price"] < 100, products))
print(price)

name_and_price = list(map(lambda p: (p["name"], p["price"]), products))
print(name_and_price)

sort_price = list(sorted(products, key=lambda p: (p["price"])))
print(sort_price)

total_price = reduce(lambda total, p: total + p["price"], products, 0)
print(total_price)


# ამოცანა 4 ----------------------------------

def recursive_total(n):
    if n == 1:
        return 1
    return n + recursive_total(n - 1)

print(recursive_total(5))