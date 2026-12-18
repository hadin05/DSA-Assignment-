"""
AVL Tree - insertion with automatic balancing.

After every insertion we walk back up the path to the root, update each
node's height, compute its balance factor (left height - right height) and,
if the factor leaves the range [-1, 1], fix it with rotations:

    Left-Left   (LL)  -> single right rotation
    Right-Right (RR)  -> single left rotation
    Left-Right  (LR)  -> left rotation on child, then right rotation
    Right-Left  (RL)  -> right rotation on child, then left rotation
"""


class Node:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None
        self.height = 1  # a new node is a leaf


class AVLTree:
    def __init__(self, verbose=False):
        self.root = None
        self.verbose = verbose  # print which rotation is performed

    # ---------- helpers ----------
    @staticmethod
    def height(node):
        return node.height if node else 0

    def balance_factor(self, node):
        return self.height(node.left) - self.height(node.right) if node else 0

    def _update_height(self, node):
        node.height = 1 + max(self.height(node.left), self.height(node.right))

    def _log(self, msg):
        if self.verbose:
            print("  ->", msg)

    # ---------- rotations ----------
    def rotate_right(self, y):
        x = y.left
        t2 = x.right
        x.right = y
        y.left = t2
        self._update_height(y)
        self._update_height(x)
        return x  # new root of this subtree

    def rotate_left(self, x):
        y = x.right
        t2 = y.left
        y.left = x
        x.right = t2
        self._update_height(x)
        self._update_height(y)
        return y  # new root of this subtree

    # ---------- insertion ----------
    def insert(self, key):
        self.root = self._insert(self.root, key)

    def _insert(self, node, key):
        # 1. normal BST insertion
        if node is None:
            return Node(key)
        if key < node.key:
            node.left = self._insert(node.left, key)
        elif key > node.key:
            node.right = self._insert(node.right, key)
        else:
            return node  # duplicates are not allowed

        # 2. update height of this ancestor
        self._update_height(node)

        # 3. check whether this node became unbalanced
        balance = self.balance_factor(node)

        # 4. fix the imbalance (4 cases)
        if balance > 1 and key < node.left.key:            # Left-Left
            self._log(f"Imbalance at {node.key}: LL case -> right rotation")
            return self.rotate_right(node)

        if balance < -1 and key > node.right.key:          # Right-Right
            self._log(f"Imbalance at {node.key}: RR case -> left rotation")
            return self.rotate_left(node)

        if balance > 1 and key > node.left.key:            # Left-Right
            self._log(f"Imbalance at {node.key}: LR case -> left then right rotation")
            node.left = self.rotate_left(node.left)
            return self.rotate_right(node)

        if balance < -1 and key < node.right.key:          # Right-Left
            self._log(f"Imbalance at {node.key}: RL case -> right then left rotation")
            node.right = self.rotate_right(node.right)
            return self.rotate_left(node)

        return node  # already balanced

    # ---------- traversal / display ----------
    def inorder(self):
        result = []

        def walk(n):
            if n:
                walk(n.left)
                result.append(n.key)
                walk(n.right)

        walk(self.root)
        return result

    def preorder(self):
        result = []

        def walk(n):
            if n:
                result.append(n.key)
                walk(n.left)
                walk(n.right)

        walk(self.root)
        return result

    def is_balanced(self):
        def check(n):
            if n is None:
                return True
            return abs(self.balance_factor(n)) <= 1 and check(n.left) and check(n.right)

        return check(self.root)

    def print_tree(self, node=None, level=0, prefix="Root: ", first=True):
        if first:
            node = self.root
        if node is not None:
            print(" " * (level * 4) + prefix + f"{node.key} (h={node.height}, bf={self.balance_factor(node)})")
            if node.left or node.right:
                self.print_tree(node.left, level + 1, "L--- ", False)
                self.print_tree(node.right, level + 1, "R--- ", False)


if __name__ == "__main__":
    tree = AVLTree(verbose=True)
    values = [10, 20, 30, 40, 50, 25]  # triggers RR, RR and RL cases
    for v in values:
        print(f"Inserting {v}")
        tree.insert(v)

    print("\nFinal tree:")
    tree.print_tree()
    print("\nInorder  :", tree.inorder())
    print("Preorder :", tree.preorder())
    print("Balanced :", tree.is_balanced())
