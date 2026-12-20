class Node:
    def __init__(self, item):
        self.item = item
        # Links allow moving in either direction without scanning the list.
        self.prev = None
        self.next = None


class DeQueue:
    """Deque backed by a doubly linked list; end operations take O(1)."""

    def __init__(self):
        # Keeping both endpoints makes insertion and removal at either end O(1).
        self._front = None
        self._back = None
        self._size = 0

    def is_empty(self):
        return self._size == 0

    def length(self):
        return self._size

    def insertAtFront(self, item):
        node = Node(item)
        node.next = self._front
        if self.is_empty():
            self._back = node
        else:
            self._front.prev = node
        self._front = node
        self._size += 1

    def insertAtEnd(self, item):
        node = Node(item)
        node.prev = self._back
        if self.is_empty():
            self._front = node
        else:
            self._back.next = node
        self._back = node
        self._size += 1

    def deleteAtFront(self):
        if self.is_empty():
            raise IndexError("Queue is Empty")

        item = self._front.item
        self._front = self._front.next
        self._size -= 1
        if self.is_empty():
            self._back = None
        else:
            self._front.prev = None
        return item

    def deleteAtEnd(self):
        if self.is_empty():
            raise IndexError("Queue is Empty")

        item = self._back.item
        self._back = self._back.prev
        self._size -= 1
        if self.is_empty():
            self._front = None
        else:
            self._back.next = None
        return item

    def peekStart(self):
        if self.is_empty():
            raise IndexError("Queue is Empty")
        return self._front.item

    def peekEnd(self):
        if self.is_empty():
            raise IndexError("Queue is Empty")
        return self._back.item

    def all(self):
        # Traversing the nodes creates a shallow list copy in O(n) time and space.
        items = []
        current = self._front
        while current is not None:
            items.append(current.item)
            current = current.next
        return items
