# ამოცანა 1 ----------------------------------

lst = [5, 10, 11, 45, 20, 50]

total = 0
average = 0
count = 0
for item in lst:
    total += item
    count += 1

print("The sum is: ", total)
print("The average is: ", total/count)

# ამოცანა 2 ----------------------------------

lst = ['a', 'b', 2, 4, 2, 'c', 'j', 1, 'b', 'd', 'c', 4, 1]
new_lst = []

for i in lst:
    if i not in new_lst:
        new_lst.append(i)
    
print(new_lst)

# ამოცანა 3 ----------------------------------

lst1 = []

import random

for i in range(20):
    random_number = random.randint(-50, 50)
    lst1.append(random_number)

lst2 = []

for i in lst1:
    if (i%2 == 0):
        lst2.append(i)

print(lst1)
print(lst2)

# ამოცანა 4 ----------------------------------

long_names = []
short_names = []
break_words = ["stop", "exit", "quit"]

while True:
    word = input("Enter name: ").lower()

    if word in break_words:
        break

    word = word.capitalize()

    if (len(word) > 3):
        long_names.append(word)
    else:
        short_names.append(word)

print(long_names)
print(short_names)