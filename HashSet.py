from dataclasses import dataclass
from typing import List


@dataclass
class HashSet:
    buckets: List[List] = None
    size: int = 0

    def init(self):
        self.size = 0
        self.buckets = [[] for i in range(8)]

    # Computes hash value for a word (a string)
    def get_hash(self, word):
        add = []
        counter = 1
        add2 = 0
        for i in word:
            add.append(ord(i))
        for j in add:
            add2 += counter * j
            counter += 1
        return add2 % len(self.buckets)

    # Doubles size of bucket list
    def rehash(self):
        self.size = 0
        old_buckets = self.buckets
        self.buckets = [[] for i in range(len(self.buckets) * 2)]
        for i in old_buckets:
            for j in i:
                self.add(j)
        return self.buckets

    # Adds a word to set if not already added
    def add(self, word):
        if self.contains(word):
            pass
        else:
            self.buckets[self.get_hash(word)].append(word)
            self.size += 1
        if self.size / (len(self.buckets)) >= 1:
            self.rehash()

    # Returns a string representation of the set content
    def to_string(self):
        s = '{ '
        for i in self.buckets:
            for j in i:
                s += str(j) + " "
        s += '}'
        return s

    # Returns current number of elements in set
    def get_size(self):
        return self.size

    # Returns True if word in set, otherwise False
    def contains(self, word):
        if word in self.buckets[self.get_hash(word)]:
            return True
        else:
            return False

    # Returns current size of bucket list
    def bucket_list_size(self):
        return len(self.buckets)

    # Removes word from set if there, does nothing
    # if word not in set
    def remove(self, word):
        for i in self.buckets:
            if word in i:
                i.remove(word)
                self.size -= 1
        else:
            pass

    # Returns the size of the bucket with most elements
    def max_bucket_size(self):
        largest = 0
        for i in self.buckets:
            if len(i) > largest:
                largest = len(i)
        return largest

    # Returns the ratio of buckets of lenght zero.
    # That is: number of zero buckets divided by number of buckets
    def zero_bucket_ratio(self):
        zero = 0
        for i in self.buckets:
            if len(i) == 0:
                zero += 1
        ratio = zero / len(self.buckets)
        return ratio
