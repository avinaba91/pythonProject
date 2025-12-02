import time

class Node:
    def __init__(self, key, value, timestamp):
        self.key = key
        self.value = value
        self.timestamp = timestamp
        self.left = None
        self.right = None

class MRUCache:
    def __init__(self, capacity):
        self.capacity = capacity
        self.root = None
        self.map = {}  # key -> node
        self.counter = 0  # to simulate timestamp

    # ---------- BST Helper Methods ----------
    def insert(self, root, node):
        """Insert node into BST by timestamp."""
        if not root:
            return node
        if node.timestamp < root.timestamp:
            root.left = self.insert(root.left, node)
        else:
            root.right = self.insert(root.right, node)
        return root

    def find_max(self, root):
        """Find node with maximum timestamp (most recently used)."""
        current = root
        while current.right:
            current = current.right
        return current

    def delete(self, root, timestamp):
        """Delete node by timestamp."""
        if not root:
            return None
        if timestamp < root.timestamp:
            root.left = self.delete(root.left, timestamp)
        elif timestamp > root.timestamp:
            root.right = self.delete(root.right, timestamp)
        else:
            # Node found
            if not root.left:
                return root.right
            elif not root.right:
                return root.left
            # Two children: replace with inorder predecessor
            temp = self.find_max(root.left)
            root.timestamp, root.key, root.value = temp.timestamp, temp.key, temp.value
            root.left = self.delete(root.left, temp.timestamp)
        return root

    # ---------- Cache Methods ----------
    def get(self, key):
        if key not in self.map:
            return -1

        node = self.map[key]
        # Remove old node from BST
        self.root = self.delete(self.root, node.timestamp)

        # Update timestamp
        self.counter += 1
        node.timestamp = self.counter

        # Re-insert as most recently used
        self.root = self.insert(self.root, node)
        return node.value

    def put(self, key, value):
        if key in self.map:
            # Update existing key
            node = self.map[key]
            self.root = self.delete(self.root, node.timestamp)
            self.counter += 1
            node.value = value
            node.timestamp = self.counter
            self.root = self.insert(self.root, node)
            return

        if len(self.map) >= self.capacity:
            # Evict most recently used node
            mru_node = self.find_max(self.root)
            print(f"Evicting MRU key: {mru_node.key}")
            self.root = self.delete(self.root, mru_node.timestamp)
            del self.map[mru_node.key]

        # Insert new node
        self.counter += 1
        new_node = Node(key, value, self.counter)
        self.root = self.insert(self.root, new_node)
        self.map[key] = new_node

    def __repr__(self):
        """In-order print for visualization."""
        items = []
        def inorder(node):
            if not node:
                return
            inorder(node.left)
            items.append((node.key, node.value, node.timestamp))
            inorder(node.right)
        inorder(self.root)
        return str(items)

# ---------- Example Usage ----------
if __name__ == "__main__":
    cache = MRUCache(3)
    cache.put(1, 'A')
    cache.put(2, 'B')
    cache.put(3, 'C')
    print("Cache:", cache)

    cache.get(2)  # Mark key=2 as MRU
    cache.put(4, 'D')  # Evicts key=2 (most recently used)
    print("Cache after operations:", cache)
