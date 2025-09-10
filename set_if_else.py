"""
-- problem 1 : Unique or Duplicate (set + if-else)
-- Write a program that takes a list of numbers. If all elements are unique, print -- "All unique", else print "Duplicates found".

👉 Example Input: [1, 2, 3, 4, 5] → Output: All unique
👉 Example Input: [1, 2, 3, 2, 5] → Output: Duplicates found

"""

val = [1, 2, 3, 4, 5]
val2 = [1, 2, 3, 2, 5]


if len(val) != len(set(val)):
    print("Duplicates found")
else:
    print("All unique")

if len(val2) != len(set(val2)):
    print("Duplicates found")
else:
    print("All unique")



"""
-- problem 2 : Set Operations (set + for loop)
    Find all unique vowels in a string.
👉 Example Input: "Programming is awesome"
👉 Example Output: {'a', 'i', 'o', 'e'}

"""

temp_str = "Programming is awesome"
temp_list = []
vowels = "aeiou"
for i in temp_str:
    if i in vowels:
        temp_list.append(i)
temp_set = set(temp_list)
print(temp_set)


"""
-- problem 3 : Unique Number Collector (set + while loop)
   Keep asking user for numbers until -1. Store unique numbers in a set.
👉 Example Input: 5, 10, 5, 20, -1
👉 Example Output:

Unique Numbers: {10, 20, 5}


"""

unique_numbers = set()

while True:
    n = int(input("enter your number : "))
    if n == -1:
        break
    unique_numbers.add(n)
print(unique_numbers)