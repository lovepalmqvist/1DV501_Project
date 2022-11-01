input_file = input("What is the name of the file to read?: ")
lst = set()

with open(input_file, 'r', encoding='utf-8') as file:
    for line in file:
        n = line.strip()
        n = n.upper()
        lst.add(n)

print("Number of unique words is:", len(lst))