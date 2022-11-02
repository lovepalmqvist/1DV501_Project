import BstMap as bst


map = bst.BstMap()
value = 0
lst = []

input_file = input("What is the name of the file to read?: ")

with open(input_file, 'r', encoding='utf-8') as file:
    for line in file:
        key = line.strip()
        key = key.upper()
        value = map.get(key)
        if value is not None:
            value += 1
        else:
            value = 1
        map.put(key, value)

<<<<<<< HEAD
=======
        # if map.get(key) is not None:
        #    map.put(key, map.get(key) + 1)
        # else:
        #    map.put(key, 1)

>>>>>>> 84de2bb9fb2e572cccb51278dd327752c86f95e4
print("Number of tree nodes:", map.size())
print("Max depth:", map.max_depth())
print("Count leafs:", map.count_leafs())
print()

for tpl in map.as_list():
    if len(tpl[0]) > 4:
        lst.append(tpl)

sorted_lst = sorted(lst, key=lambda x: x[1], reverse=True)
print('Top ten most used words in read file:')
for i in range(10):
    print(sorted_lst[i][0], sorted_lst[i][1])
