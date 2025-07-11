class BSTNode:
    def height(self):
        if self.val is None:
            return 0
        left = 0 if self.left is None else self.left.height()
        right = 0 if self.right is None else self.right.height()

        return max(left, right) + 1

    # don't touch below this line

    def __init__(self, val=None):
        self.left = None
        self.right = None
        self.val = val

    def insert(self, val):
        if not self.val:
            self.val = val
            return

        if self.val == val:
            return

        if val < self.val:
            if self.left:
                self.left.insert(val)
                return
            self.left = BSTNode(val)
            return

        if self.right:
            self.right.insert(val)
            return
        self.right = BSTNode(val)
