import HashSet as hset


words = hset.HashSet()
words.init()

names = input("What is the name of the file to read?: ")
with open(names, 'r', encoding='utf-8') as file:
    for line in file:
        n = line.strip()
        n = n.lower()
        words.add(n)

print("Number of unique words is:", words.get_size())

mx = words.max_bucket_size()
print("\nmax bucket:", mx)
buckets = words.bucket_list_size()
print("bucket list size:", buckets)
zero_buckets_ratio = words.zero_bucket_ratio()
print("zero bucket ratio:", round(zero_buckets_ratio, 2))
