"""
-- problem 1 : Tuple Index Search (tuple + for loop)
   Find all indexes of element 20 in a tuple.
👉 Example Input: (10, 20, 30, 40, 20, 50)
👉 Example Output:

20 found at indexes: [1, 4]

"""
temp_tuple = (10, 20, 30, 40, 20, 50)
find_index = []
search = 20
for index , item in enumerate(temp_tuple):
    if item == search:
        find_index.append(index)
print(find_index)


"""
-- problem 2 : Tuple Traversal (tuple + while loop)
   Traverse tuple and print elements.
👉 Example Input: (100, 200, 300)
👉 Example Output:

100
200
300

"""

t = (100, 200, 300)
i = 0
while i < len(t):
    print(t[i])
    i += 1