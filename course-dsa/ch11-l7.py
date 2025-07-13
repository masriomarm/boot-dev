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
        new_node = RBNode(val)
        new_node.parent = None
        new_node.left = self.nil
        new_node.right = self.nil
        new_node.red = True

        parent = None
        current = self.root
        while current != self.nil:
            parent = current
            if new_node.val < current.val:
                current = current.left
            elif new_node.val > current.val:
                current = current.right
            else:
                # duplicate, just ignore
                return

        new_node.parent = parent
        if parent is None:
            self.root = new_node
        elif new_node.val < parent.val:
            parent.left = new_node
        else:
            parent.right = new_node

        self.fix_insert(new_node)

    def fix_insert(self, new_node: RBNode):
        current: RBNode = new_node
        # 3. [ ] While the current node is not the root and has a red parent:
        while current != self.root and current.parent and current.parent.red:
            # 4. [x] Identify the "parent", "grandparent", and "uncle" nodes of the newly inserted node
            parent: RBNode = current.parent
            grandparent: RBNode = current.parent.parent
            uncle: RBNode = RBNode(None)
            # 5. [x] If the parent is a right child of the grandparent:
            if parent == grandparent.right:
                uncle = grandparent.left
                # 6. [x] If the uncle is red:
                if uncle.red:
                    # 7. [x] Recolor the uncle and parent to black
                    # 8. [x] Recolor the grandparent to red
                    # 9. [x] Move up the tree by making the current node the grandparent
                    uncle.red = False
                    parent.red = False
                    grandparent.red = True
                    current = grandparent
                # 10. [x] If the uncle is black:
                elif not uncle.red:
                    # 11. [x] If the current node is the left child of the parent:
                    if current == parent.left:
                        # 12. [x] Move up the tree by making the current node the parent
                        # 13. [x] Rotate right around the current node
                        # 14. [x] Set the parent to be the current node's parent
                        current = parent
                        self.rotate_right(current)
                        parent = current.parent
                    # 15. [x] Recolor the parent to black
                    # 16. [x] Recolor the grandparent to red
                    # 17. [x] Rotate left around the grandparent
                    parent.red = False
                    grandparent.red = True
                    self.rotate_left(grandparent)
            # 18. [x] If the parent is a left child of the grandparent:
            if parent == grandparent.left:
                # 19. [x] If the uncle is red:
                uncle = grandparent.right
                if uncle.red:
                    # 20. [x] Recolor the uncle and parent to black
                    # 21. [x] Recolor the grandparent to red
                    # 22. [x] Move up the tree by making the current node the grandparent
                    parent.red = False
                    uncle.red = False
                    grandparent.red = True
                    current = grandparent
                # 23. [x] If the uncle is black:
                elif not uncle.red:
                    # 24. [x] If the current node is the right child of the parent:
                    if current == parent.right:
                        # 25. [x] Move up the tree by making the current node the parent
                        # 26. [x] Rotate left around the current node
                        # 27. [x] Set the parent to be the current node's parent
                        current = parent
                        self.rotate_left(current)
                        parent = current.parent
                    # 28. [x] Recolor the parent to black
                    # 29. [x] Recolor the grandparent to red
                    # 30. [x] Rotate right around the grandparent
                    parent.red = False
                    grandparent.red = True
                    self.rotate_right(grandparent)
        self.root.red = False

    def exists(self, val):
        curr = self.root
        while curr != self.nil and val != curr.val:
            if val < curr.val:
                curr = curr.left
            else:
                curr = curr.right
        return curr

    def rotate_left(self, pivot_parent):
        if pivot_parent == self.nil or pivot_parent.right == self.nil:
            return
        pivot = pivot_parent.right
        pivot_parent.right = pivot.left
        if pivot.left != self.nil:
            pivot.left.parent = pivot_parent

        pivot.parent = pivot_parent.parent
        if pivot_parent.parent is None:
            self.root = pivot
        elif pivot_parent == pivot_parent.parent.left:
            pivot_parent.parent.left = pivot
        else:
            pivot_parent.parent.right = pivot
        pivot.left = pivot_parent
        pivot_parent.parent = pivot

    def rotate_right(self, pivot_parent):
        if pivot_parent == self.nil or pivot_parent.left == self.nil:
            return
        pivot = pivot_parent.left
        pivot_parent.left = pivot.right
        if pivot.right != self.nil:
            pivot.right.parent = pivot_parent

        pivot.parent = pivot_parent.parent
        if pivot_parent.parent is None:
            self.root = pivot
        elif pivot_parent == pivot_parent.parent.right:
            pivot_parent.parent.right = pivot
        else:
            pivot_parent.parent.left = pivot
        pivot.right = pivot_parent
        pivot_parent.parent = pivot
