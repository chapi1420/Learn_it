"""Binary tree

A tree where every node has at most two children: left and right.
Most tree functions follow the same recursive pattern:
handle the empty tree (None), then combine the answers for the left and right subtrees.
"""


class Node:
    def __init__(self, value, left=None, right=None):
        self.value = value
        self.left = left
        self.right = right

    def __str__(self):
        return str(self.value)


def inorder_traversal(root):
    """Left, root, right. For a binary search tree this gives sorted order."""
    if root is None:
        return []
    return inorder_traversal(root.left) + [root.value] + inorder_traversal(root.right)


def preorder_traversal(root):
    """Root, left, right. Useful for copying a tree."""
    if root is None:
        return []
    return [root.value] + preorder_traversal(root.left) + preorder_traversal(root.right)


def postorder_traversal(root):
    """Left, right, root. Useful for deleting a tree (children before parent)."""
    if root is None:
        return []
    return postorder_traversal(root.left) + postorder_traversal(root.right) + [root.value]


def height(root):
    """Number of edges on the longest path from the root down to a leaf. An empty tree has height -1."""
    if root is None:
        return -1
    return 1 + max(height(root.left), height(root.right))


def count_nodes(root):
    if root is None:
        return 0
    return 1 + count_nodes(root.left) + count_nodes(root.right)


def is_balanced(root):
    """True if, at every node, the left and right heights differ by at most 1.

    This simple version is O(n^2) because it recomputes heights.
    Challenge: make it O(n) by returning the height and the balance check together.
    """
    if root is None:
        return True
    if abs(height(root.left) - height(root.right)) > 1:
        return False
    return is_balanced(root.left) and is_balanced(root.right)


if __name__ == "__main__":
    #       1
    #      / \
    #     2   3
    #    / \
    #   4   5
    root = Node(1, Node(2, Node(4), Node(5)), Node(3))

    print("Inorder traversal:  ", inorder_traversal(root))
    print("Preorder traversal: ", preorder_traversal(root))
    print("Postorder traversal:", postorder_traversal(root))
    print("Height of tree:     ", height(root))
    print("Total nodes:        ", count_nodes(root))
    print("Is it balanced?     ", is_balanced(root))
