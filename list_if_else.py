"""
-- problem 1 : Voting Eligibility (list + if-else),
-- Given a list of tuples [(name, age), ...], 
-- check who is eligible to vote (age ≥ -- 18). 
-- Print eligible and not-eligible names separately.

👉 Example Input: [("Rafi", 20), ("Mina", 16), ("Kamal", 25)]
👉 Example Output:

Eligible: Rafi, Kamal
Not Eligible: Mina

"""
voters = [("Rafi", 20), ("Mina", 16), ("Kamal", 25)]

eligible = []
not_eligible = []

for name, age in voters:
    if 18 <= age <= 80:
        eligible.append(name)
    elif 1 <= age <= 17:
        not_eligible.append(name)

print(f"Eligible: {',' .join(eligible)}")
print(f"Not Eligible: {','. join(not_eligible)}")


"""
-- problem 2 : List Flattening (list + for loop)
    Given a nested list, flatten it.
👉 Example Input: [[1, 2], [3, 4], [5]]
👉 Example Output: [1, 2, 3, 4, 5]

"""
        
nested_list =    [[1, 2], [3, 4], [5]]     
new_list = []

for item in nested_list:
    new_list.extend(item)
print(new_list)

# while loop : practice problems 


"""
-- problem 3 : List Pop Simulation (list + while loop)
   Keep popping elements until list is empty.
👉 Example Input: [10, 20, 30]
👉 Example Output:

Removed: 30
Removed: 20
Removed: 10
List is empty now

"""

temp_list = [10, 20, 30]
empty = []
i = 1
while len(temp_list) > 0:
    re = temp_list.pop()
    print(f"Removed : {re}")
    i -= 1
print("List is empty now")



"""
-- problem 4 : Sum Until Limit (list + while loop)
   Keep adding numbers until sum exceeds 100. Print how many numbers were added.
👉 Example Input: [20, 30, 25, 40, 15]
👉 Example Output:

Sum exceeded 100 after adding 4 numbers

"""

final_output = []
number = 0
while True:
    num = int(input("Enter number to reach total sum 100: "))
    
    number += num
    final_output.append(num)
    if 100 <= number:
        print(f"Sum exceeded 100 after adding {len(final_output)} numbers")
        break