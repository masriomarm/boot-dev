class RBNode:
    def __init__(self, val):
        self.red = False
        self.parent = None
        self.val = val
        self.left = None
        self.right = None


class RBTree:
    def __init__(self):
        self.nil = RBNode(None)
        self.nil.red = False
        self.nil.left = None
        self.nil.right = None
        self.root = self.nil

    def insert(self, val):
        node = RBNode(val)
        node.left = self.nil
        node.right = self.nil
        node.red = True

        # find parent node if any
        parent = None
        current = self.root
        while current != self.nil:
            parent = current
            if node.val < current.val:
                current = current.left
            elif node.val > current.val:
                current = current.right
            else:
                return

        # insert new node
        node.parent = parent
        if node.parent is None:
            self.root = node
        else:
            if node.val < parent.val:
                parent.left = node
            if node.val > parent.val:
                parent.right = node
