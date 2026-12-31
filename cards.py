
import random

class Node:
    def __init__(self, val):
        self.val = val
        self.priority = random.random()
        self.left = None
        self.right = None
        self.size = 1


def get_size(root):
    return root.size if root else 0


def update(root):
    if root:
        root.size = 1 + get_size(root.left) + get_size(root.right)


def merge(a, b):
    if not a:
        return b
    if not b:
        return a

    if a.priority > b.priority:
        a.right = merge(a.right, b)
        update(a)
        return a

    b.left = merge(a, b.left)
    update(b)
    return b


def split(root, k):
    if not root:
        return None, None

    if get_size(root.left) >= k:
        a, root.left = split(root.left, k)
        update(root)
        return a, root

    root.right, b = split(
        root.right, k - get_size(root.left) - 1
    )
    update(root)
    return root, b


class Solution:
    def rotation(self, n):
        root = None

        for k in range(n, 0, -1):
            root = merge(Node(k), root)

            length = get_size(root)
            r = k % length

            if r:
                a, b = split(root, length - r)
                root = merge(b, a)

        result = []
        stack = []
        curr = root

        while curr or stack:
            while curr:
                stack.append(curr)
                curr = curr.left

            curr = stack.pop()
            result.append(curr.val)
            curr = curr.right

        return result
