# Most Problems of Binary Search Tree follows a recursive approach where we process the root node, its left child and the right child.
# Search whether by BFS or DFS are both O(n) time complexity and O(n) space complexity in worst case.

from typing import Optional

class Node:
    def __init__(self, value: int):
        self.data: int = value
        self.left: Optional[Node] = None
        self.right: Optional[Node] = None

class BinarySearchTree:
    def __init__(self):
        self.root = None

    def insert(self, root: Optional[Node], value: int):
        if not root:
            return Node(value)
        
        if value < root.data:
            root.left = self.insert(root.left, value)
        elif value > root.data:
            root.right = self.insert(root.right, value)
        return root

    def inorder(self, root: Optional[Node]):
        if not root:
            return []
        
        left = self.inorder(root.left)
        current = [root.data]
        right = self.inorder(root.right)
        return left + current + right

    def postorder(self, root: Optional[Node]):
        if not root:
            return []
        
        left = self.postorder(root.left)
        right = self.postorder(root.right)
        current = [root.data]
        return left + right + current

    def preorder(self, root: Optional[Node]):
        if not root:
            return []
            
        current = [root.data]
        left = self.preorder(root.left)
        right = self.preorder(root.right)
        return current + left + right
        

    def dfs(self, root, value):
        if not root:
            return False
        
        if root.data == value:
            return True
        
        if root.data < value:
            return self.dfs(root.right, value)
        
        if root.data > value:
            return self.dfs(root.left, value)
        

    def getLevel(self, root):
        
        if not root:
            return 0

        # Root represents a level
        # Add the height of the left tree or the right tree whichever is maximum
        return 1 + max(self.getLevel(root.left), self.getLevel(root.right)) \


    def getSum(self, root):
        if not root:
            return 0
        
        return root.data + self.getSum(root.left) + self.getSum(root.right)

    


    def getKthSmallest(self, root, k):
        try:
            return self.inorder(root)[k-1]
        except:
            return None
            




if __name__ == "__main__":
    bst = BinarySearchTree()
    bst.root = bst.insert(bst.root, 1)
    bst.insert(bst.root, 3)
    bst.insert(bst.root, 5)
    bst.insert(bst.root, 2)
    bst.insert(bst.root, 7)
    bst.insert(bst.root, 4)
    bst.insert(bst.root, 6)
    
    # Print Binary Search Tree
    print("Inorder Traveral:", bst.inorder(bst.root))
    print("Preorder Traveral:", bst.preorder(bst.root))
    print("Postorder Traveral:", bst.postorder(bst.root))

    # Search for values
    print("2 present? :", bst.dfs(bst.root, 2))
    print("11 present? :", bst.dfs(bst.root, 11))

    # Find the hight of the tree
    print("Tree Height:", bst.getLevel(bst.root))
    
    # Find the total sum of elements in the tree
    print("Total Sum:", bst.getSum(bst.root))

    # Find the kth smallest element
    print("2nd smallest element:", bst.getKthSmallest(bst.root, 2))