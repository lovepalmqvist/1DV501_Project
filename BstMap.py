from dataclasses import dataclass
from typing import Any

# The BstMap class is a binary search tree based implementation of
# a map (or dictionary). It works for any type of values and for
# all types keys that are comparable ==> we can compare keys using
# the operators < and >.


# The Node class is responsible for most of the work.
# Each call to the BstMap class is just delegated to the
# root node which starts a recursive sequence of calls to
# handle the request. Notice: All Node methods are recursive.
@dataclass
class Node:
    key: Any = None  # the key
    value: Any = None  # the value
    left: Any = None  # left child (a Node)
    right: Any = None  # right child (a Node)

    def put(self, key, value):
        new = Node(key, value)
        if self.key == key:
            self.value = value
        elif self.key > key:
            if self.left is None:
                self.left = new
            else:
                self.left.put(key, value)
        else:
            if self.right is None:
                self.right = new
            else:
                self.right.put(key, value)

    def to_string(self):
        def qw(self):
            nonlocal string
            if self.left is not None:
                qw(self.left)
            string += '(' + str(self.key) + ',' + str(self.value) + ')' + " "
            if self.right is not None:
                qw(self.right)
        string = ""
        qw(self)
        return string

    def count(self):
        def qw(self):
            nonlocal count
            if self.left is not None:
                qw(self.left)
            count += 1
            if self.right is not None:
                qw(self.right)
        count = 0
        qw(self)
        return count

    def get(self, key):
        if key < self.key:
            if self.left is None:
                return None
            return self.left.get(key)
        elif key > self.key:
            if self.right is None:
                return None
            return self.right.get(key)
        else:
            return self.value

    def max_depth(self):
        if self.left is not None:
            left_depth = self.left.max_depth()
        else:
            left_depth = 0
        if self.right is not None:
            right_depth = self.right.max_depth()
        else:
            right_depth = 0
        return max(left_depth, right_depth) + 1

        # if self.left and self.right:
        #     return max(self.left.max_depth(), self.right.max_depth()) + 1
        # elif self.left:
        #     return self.left.max_depth() + 1
        # elif self.right:
        #     return self.right.max_depth() + 1
        # else:
        #     return 1

    def count_leafs(self):
        if self.right is None and self.left is None:
            return 1
        count = 0
        if self.right is not None:
            count += self.right.count_leafs()
        if self.left is not None:
            count += self.left.count_leafs()
        return count

        # def qw(self):
        #    nonlocal count
        #    if self.left is None and self.right is None:
        #        count += 1
        #    if self.left is not None:
        #        qw(self.left)
        #    if self.right is not None:
        #        qw(self.right)
        # count = 0
        # qw(self)
        # return count

    # https://stackoverflow.com/questions/33326725/python-recursion-find-number-of-leaves-of-binary-tree

    # We do a left-to-right in-order traversal of the tree
    # to get the key-value pairs sorted base on their keys
    def as_list(self, lst):
<<<<<<< HEAD
        if self.left is None:
            lst.append((self.key, self.value))
        if self.left is not None:
            self.left.as_list(lst)
            lst.append((self.key, self.value))
=======
        if self.left is not None:
            self.left.as_list(lst)
        lst.append((self.key, self.value))
>>>>>>> 84de2bb9fb2e572cccb51278dd327752c86f95e4
        if self.right is not None:
            self.right.as_list(lst)
        return lst

<<<<<<< HEAD
    # if self.left is not None:
    #    self.left.as_list(lst)
    # lst += self.key, self.value
    # if self.right is not None:
    #    self.right.as_list(lst)
    # lst_tpl = [x for x in zip(*[iter(lst)]*2)]
    # return lst_tpl

=======
>>>>>>> 84de2bb9fb2e572cccb51278dd327752c86f95e4
    # https://www.askpython.com/python/list/python-list-of-tuples

# The BstMap class is rather simple. It basically just takes care
# of the case when the map is empty. All other cases are delegated
# to the root node ==> the Node class.
#
# The class below is complete ==> not to be changed


@dataclass
class BstMap:
    root: Node = None

    # Adds a key-value pair to the map
    def put(self, key, value):
        if self.root is None:           # Empty, add first node
            self.root = Node(key, value, None, None)
        else:
            self.root.put(key, value)

    # Returns a string representation of all the key-value pairs
    def to_string(self):
        if self.root is None:           # Empty, return empty brackets
            return "{ }"
        else:
            res = "{ "
            res += self.root.to_string()
            res += "}"
        return res

    # Returns the current number of key-value pairs in the map
    def size(self):
        if self.root is None:
            return 0
        else:
            return self.root.count()

    # Returns the value for a given key. Returns None
    # if key doesn't exist (or map is empty)
    def get(self, key):
        if self.root is None:
            return None
        else:
            return self.root.get(key)

    # Returns the maximum tree depth. That is, the length
    # (counted in nodes) of the longest root-to-leaf path
    def max_depth(self):
        if self.root is None:
            return 0
        else:
            return self.root.max_depth()

    # Returns a leaf node count. That is, the number of nodes
    # with no children
    def count_leafs(self):
        if self.root is None:
            return 0
        else:
            return self.root.count_leafs()

    # Returns a sorted list of all key-value pairs in the map.
    # Each key-value pair is represented as a tuple and the
    # list is sorted on the keys ==> left-to-right in-order
    def as_list(self):
        lst = []
        if self.root is None:
            return lst
        else:
            return self.root.as_list(lst)
