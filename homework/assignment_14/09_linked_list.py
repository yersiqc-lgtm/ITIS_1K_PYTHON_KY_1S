class Node:
    def __init__(self, value):
        self.value = value
        self.next = None

class LinkedList:
    def __init__(self):
        self.head = None

    def append(self, value):
        node = Node(value)
        if self.head is None:
            self.head = node
        else:
            current = self.head
            while current.next is not None:
                current = current.next
            current.next = node

    def to_list(self):
        values = []
        current = self.head
        while current is not None:
            values.append(current.value)
            current = current.next
        return values

    def prepend(self, value):
        node = Node(value)
        node.next = self.head
        self.head = node

lst = LinkedList()
assert lst.to_list() == []
lst.append(1)
lst.append(2)
lst.append(3)
assert lst.to_list() == [1, 2, 3]
assert lst.head.next.value == 2
assert lst.head.next.next.next is None

lst.prepend(0)
assert lst.to_list() == [0, 1, 2, 3]
