class Patient:
    def __init__(self, name, urgency):
        self.name = name
        self.urgency = urgency



class MinHeap:
    def __init__(self):
        self.data = []

    def insert(self, patient):
        self.data.append(patient)
        self._bubble_up(len(self.data) - 1)

    def remove_min(self):
        if not self.data:
            return None
        if len(self.data) == 1:
            return self.data.pop()
        
        min_patient = self.data[0]
        self.data[0] = self.data.pop()
        self._bubble_down(0)
        return min_patient

    def peek(self):
        if self.data:
            return self.data[0]
        return None

    def print_heap(self):
        for patient in self.data:
            print(f"Patient: {patient.name}, Urgency: {patient.urgency}")

    def _bubble_up(self, index):
        while index > 0:
            parent_idx = (index - 1) // 2
            if self.data[parent_idx].urgency > self.data[index].urgency:
                self.data[parent_idx], self.data[index] = self.data[index], self.data[parent_idx]
                index = parent_idx
            else:
                break

    def _bubble_down(self, index):
        while True:
            min_idx = index
            left = 2 * index + 1
            right = 2 * index + 2

            if left < len(self.data) and self.data[left].urgency < self.data[min_idx].urgency:
                min_idx = left

            if right < len(self.data) and self.data[right].urgency < self.data[min_idx].urgency:
                min_idx = right

            if min_idx != index:
                self.data[index], self.data[min_idx] = self.data[min_idx], self.data[index]
                index = min_idx
            else:
                break




# Test the MinHeap class
if __name__ == "__main__":
    # Create a min heap
    emergency_queue = MinHeap()
    
    # Test empty heap
    print("Testing empty heap:")
    print("Peek on empty heap:", emergency_queue.peek())
    print("Remove from empty heap:", emergency_queue.remove_min())
    
    # Add patients with different urgency levels
    patients = [
        Patient("John", 3),
        Patient("Alice", 1),
        Patient("Bob", 4),
        Patient("Carol", 2),
        Patient("David", 5)
    ]
    
    print("\nInserting patients:")
    for patient in patients:
        emergency_queue.insert(patient)
        print(f"Added {patient.name} with urgency {patient.urgency}")
    
    print("\nCurrent heap state:")
    emergency_queue.print_heap()
    
    print("\nRemoving patients in order of urgency:")
    while True:
        patient = emergency_queue.remove_min()
        if not patient:
            break
        print(f"Removed {patient.name} with urgency {patient.urgency}")
    
    print("\nHeap should be empty now:")
    emergency_queue.print_heap()
