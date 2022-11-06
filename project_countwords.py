
input_file = input("What is the name of the file to read?: ")
lst = set()

with open(input_file, 'r') as file:
    for line in file:
        n = line.strip()
        n = n.lower()
        lst.add(n)

print("Number of unique words is:", len(lst))
