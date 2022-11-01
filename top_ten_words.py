input_file = input("What is the name of the file to read?: ")
lst = []
count = {}

with open(input_file, 'r', encoding='utf-8') as file:
    for line in file:
        n = line.strip()
        n = n.upper()
        if len(n) > 4:
            lst.append(n)

for i in lst:
    if i not in count:
        count[i] = 0
    count[i] += 1

sorted_dict = sorted(count.items(), key=lambda tpl: tpl[1], reverse=True)
for i in range(10):
    print(sorted_dict[i][0], sorted_dict[i][1])