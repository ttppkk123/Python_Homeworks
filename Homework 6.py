# ამოცანა 1 ----------------------------------

squares = {i: i*i for i in range(1,11)}
print(squares)


# ამოცანა 2 ----------------------------------

products = [
    {"cola": {
        "price": 1.5,
        "quantity": 10
    }},
    {"fanta": {
        "price": 2.5,
        "quantity": 5
    }},
    {"snickers": {
        "price": 3.5,
        "quantity": 12
    }},
    {"water": {
        "price": 4.5,
        "quantity": 8
    }},
    {"beer": {
        "price": 6.5,
        "quantity": 5
    }}
]

sum = 0

for product in products:
    for name in product.keys():
        print(name)
        sum += product[name]["price"]*product[name]["quantity"]
    

print(f"Total price is: {sum}")


# ამოცანა 3 ----------------------------------

fruits = {}

while True:
    word = input("Enter your favorite fruit: ").lower()

    if word == "stop":
        break

    word = word.capitalize()

    if (word in fruits):
       fruits[word] += 1
    else:
        fruits[word] = 1

print(fruits)