"""
-- problem 1 : Store student names and marks in a dictionary. Write a program to print each student’s grade (A, B, C, Fail) using if-else.

- 👉 Example Input: {"Alice":85, "Bob":60, "John":30}
👉 Example Output:

Alice → Grade A
Bob → Grade B
John → Fail

"""
students = {
    "Alice":85,
    "Bob":60,
    "John":30,
    "Asif":"59"
}

for student, marks in students.items():
    try:
        marks = int(marks)
        if 80 <= marks <= 100:
            result = "A+"
        elif 70 <= marks <= 79:
            result = "A"
        elif 60 <= marks <= 69:
            result = "A-"
        elif 50 <= marks <= 59:
            result = "B"
        elif 40 <= marks <= 49:
            result = "C"
        elif 33 <= marks <= 39:
            result = "D"
        elif 0 <= marks <= 32:
            result = "F"
        else:
            result = "invalid marks"
        print(f"{student} → Grade {result}")
    except ValueError:
        print("invalid data not-a number")
   



"""
-- problem 2 : Dictionary Key Existence (dict + if-else)
    Check if a user-input key exists in a dictionary.

👉 Example Dictionary: {"id":101, "name":"Tarek", "age":22}
👉 Input: name → Output: Value: Tarek
👉 Input: salary → Output: Key not found

"""

developer = {"id":101, "name":"Tarek", "age":22}
afq = "name"

if afq in developer:
    print(developer.get(afq))
else :
    print("key not found")


"""
-- problem 3 : Even/Odd Categorizer (list + dict + if-else)
   Take a list of numbers and categorize them into even and odd inside a dictionary.
👉 Example Input: [1, 2, 3, 4, 5, 6]
👉 Example Output: {"even": [2, 4, 6], "odd": [1, 3, 5]}

"""

example_p3 = [1, 2, 3, 4, 5, 6]

even = []
odd = []

example_dict = {
    "even":even,
    "odd":odd,
}

for i in example_p3:
    print(i)
    if i%2== 0:
        even.append(i)
    else:
        odd.append(i)
print(example_dict)


"""
-- problem 4 : Word Frequency Counter (dict + for loop)
   Count how many times each word appears in a string.
👉 Example Input: "apple banana apple orange banana apple"
👉 Example Output:

{"apple": 3, "banana": 2, "orange": 1}

"""

text = "apple banana apple orange banana apple"

text_count = {}

for item in text.split():
    if item in text_count:
        text_count[item] += 1
    else:
        text_count[item] = 1

print(text_count)



"""
-- problem 5 : Dictionary Reversal (dict + for loop)
   Reverse key-value pairs in a dictionary.
👉 Example Input: {1:"a", 2:"b", 3:"c"}
👉 Example Output: {"a":1, "b":2, "c":3}

"""

dict1 = {1:"a", 2:"b", 3:"c"}
reversed_dict = {}

for key , value in dict1.items():
    reversed_dict[value] = key

print(reversed_dict)


"""
-- problem 6 : Dictionary Search (dict + while loop)
   Continuously ask user for a key until "exit".
👉 Example Dictionary: {"id":1, "name":"Sami", "age":25}
👉 Input: name → Output: Sami
👉 Input: salary → Output: Not found
👉 Input: exit → Program stops

"""
example = {"id":1, "name":"Sami", "age":25}

while True:
    check = input("enter your key name : ")
    if check in example:
        print(example[check])
    elif check == "exit":
        break
    else:
        print("not found")
            