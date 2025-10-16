class DoctorNode:
    def __init__(self, name):
        self.name = name
        self.left = None
        self.right = None


class DoctorTree:
    def __init__(self):
        self.root = None

    def insert(self, parent_name, employee_name, side):
        if not self.root:
            if parent_name:  # If parent name is provided but tree is empty
                return False
            self.root = DoctorNode(employee_name)
            return True

        # Find parent node
        def find_parent(node):
            if not node:
                return None
            if node.name == parent_name:
                return node
            left_result = find_parent(node.left)
            if left_result:
                return left_result
            return find_parent(node.right)

        parent = find_parent(self.root)
        if not parent:
            return False

        # Add new employee on specified side
        if side.lower() == 'left':
            if parent.left:
                return False
            parent.left = DoctorNode(employee_name)
            return True
        elif side.lower() == 'right':
            if parent.right:
                return False
            parent.right = DoctorNode(employee_name)
            return True
        return False

    def preorder(self, node):
        if not node:
            return []
        return [node.name] + self.preorder(node.left) + self.preorder(node.right)

    def inorder(self, node):
        if not node:
            return []
        return self.inorder(node.left) + [node.name] + self.inorder(node.right)

    def postorder(self, node):
        if not node:
            return []
        return self.postorder(node.left) + self.postorder(node.right) + [node.name]




# Test the DoctorTree class
if __name__ == "__main__":
    # Create a doctor tree
    hospital = DoctorTree()
    
    # Test inserting root
    print("Testing root insertion:")
    print("Insert Chief of Medicine:", hospital.insert(None, "Dr. Smith", ""))
    
    # Test adding doctors under the chief
    print("\nAdding department heads:")
    print("Add Surgery Head:", hospital.insert("Dr. Smith", "Dr. Johnson", "left"))
    print("Add Medicine Head:", hospital.insert("Dr. Smith", "Dr. Williams", "right"))
    
    # Add more doctors
    print("\nAdding more doctors:")
    print("Add to Surgery:", hospital.insert("Dr. Johnson", "Dr. Brown", "left"))
    print("Add to Medicine:", hospital.insert("Dr. Williams", "Dr. Davis", "right"))
    
    # Test invalid insertions
    print("\nTesting invalid insertions:")
    print("Add to non-existent doctor:", hospital.insert("Dr. Nobody", "Dr. New", "left"))
    print("Add to occupied position:", hospital.insert("Dr. Smith", "Dr. Another", "left"))
    
    # Test traversals
    print("\nTraversals:")
    print("Preorder:", hospital.preorder(hospital.root))
    print("Inorder:", hospital.inorder(hospital.root))
    print("Postorder:", hospital.postorder(hospital.root))


# A: Trees are appropriate for the doctuor structure since they represent hierarchical relationships effectively, allowing for efficient management and traversal of the organizational structure.
# B: Different traversal methods (preorder, inorder, postorder) provide various ways to access and display the hierarchy, which can be useful for different administrative tasks and reporting needs.
# C: Heaps simulate priority queues, which are ideal for managing patients based on urgency levels, ensuring that the most critical cases are addressed first.