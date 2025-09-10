-- problem 1 : Store student names and marks in a dictionary. Write a program to print each student’s grade (A, B, C, Fail) using if-else.

- 👉 Example Input: {"Alice":85, "Bob":60, "John":30}
👉 Example Output:

Alice → Grade A
Bob → Grade B
John → Fail

-------------

-- problem 2 : Voting Eligibility (list + if-else)
-- Given a list of tuples [(name, age), ...], check who is eligible to vote (age ≥ -- 18). Print eligible and not-eligible names separately.

👉 Example Input: [("Rafi", 20), ("Mina", 16), ("Kamal", 25)]
👉 Example Output:

Eligible: Rafi, Kamal
Not Eligible: Mina


-----------------

-- problem 3 : Unique or Duplicate (set + if-else)
    Write a program that takes a list of numbers. If all elements are unique, print "All unique", else print "Duplicates found".

👉 Example Input: [1, 2, 3, 4, 5] → Output: All unique
👉 Example Input: [1, 2, 3, 2, 5] → Output: Duplicates found


-----------------

-- problem 4 : Dictionary Key Existence (dict + if-else)
    Check if a user-input key exists in a dictionary.

👉 Example Dictionary: {"id":101, "name":"Tarek", "age":22}
👉 Input: name → Output: Value: Tarek
👉 Input: salary → Output: Key not found

----------


-- problem 5 : Even/Odd Categorizer (list + dict + if-else)
    Take a list of numbers and categorize them into even and odd inside a dictionary.
👉 Example Input: [1, 2, 3, 4, 5, 6]
👉 Example Output: {"even": [2, 4, 6], "odd": [1, 3, 5]}


---------- 

-- problem 6 : Word Frequency Counter (dict + for loop)
   Count how many times each word appears in a string.
👉 Example Input: "apple banana apple orange banana apple"
👉 Example Output:

{"apple": 3, "banana": 2, "orange": 1}


-----------


-- problem 7 : List Flattening (list + for loop)
    Given a nested list, flatten it.
👉 Example Input: [[1, 2], [3, 4], [5]]
👉 Example Output: [1, 2, 3, 4, 5]


------------


-- problem 8 : Set Operations (set + for loop)
    Find all unique vowels in a string.
👉 Example Input: "Programming is awesome"
👉 Example Output: {'a', 'i', 'o', 'e'}


----------

-- problem 9 : Tuple Index Search (tuple + for loop)
   Find all indexes of element 20 in a tuple.
👉 Example Input: (10, 20, 30, 40, 20, 50)
👉 Example Output:

20 found at indexes: [1, 4]


------------


-- problem 10 : Dictionary Reversal (dict + for loop)
   Reverse key-value pairs in a dictionary.
👉 Example Input: {1:"a", 2:"b", 3:"c"}
👉 Example Output: {"a":1, "b":2, "c":3}


------------

-- problem 11 : List Pop Simulation (list + while loop)
   Keep popping elements until list is empty.
👉 Example Input: [10, 20, 30]
👉 Example Output:

Removed: 30
Removed: 20
Removed: 10
List is empty now


------------


-- problem 12 : Unique Number Collector (set + while loop)
   Keep asking user for numbers until -1. Store unique numbers in a set.
👉 Example Input: 5, 10, 5, 20, -1
👉 Example Output:

Unique Numbers: {10, 20, 5}


-------------

-- problem 13 : Tuple Traversal (tuple + while loop)
   Traverse tuple and print elements.
👉 Example Input: (100, 200, 300)
👉 Example Output:

100
200
300


-------------

-- problem 14 : Dictionary Search (dict + while loop)
   Continuously ask user for a key until "exit".
👉 Example Dictionary: {"id":1, "name":"Sami", "age":25}
👉 Input: name → Output: Sami
👉 Input: salary → Output: Not found
👉 Input: exit → Program stops


-----------

-- problem 15 : Sum Until Limit (list + while loop)
   Keep adding numbers until sum exceeds 100. Print how many numbers were added.
👉 Example Input: [20, 30, 25, 40, 15]
👉 Example Output:

Sum exceeded 100 after adding 4 numbers