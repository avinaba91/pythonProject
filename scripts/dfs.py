class Node:

    def __init__(self, value=None):
        self.value = value
        self.right = None
        self.left = None

def dfs_preorder(root: Node):
    if root == None:
        return []

    result = []
    
    def dfs(node: Node):
        if node != None:
            result.append(node.value)
            dfs(node.left)
            dfs(node.right)
        else:
            return

    dfs(root)
    return result

# Create tree
root = Node(1)
root.left = Node(2)
root.right = Node(3)
root.left.left = Node(4)
root.left.right = Node(5)

print(dfs_preorder(root))


