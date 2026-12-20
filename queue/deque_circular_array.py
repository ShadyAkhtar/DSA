class DeQueue:
    """A deque stored in a resizable circular array.

    Insertions take amortized O(1), deletions and peeks take O(1), and
    all() takes O(n). Capacity grows as needed but does not shrink.
    """

    def __init__(self):
        # Capacity is the number of slots; size is the number actually occupied.
        # _front points to the first item when nonempty and is an anchor when
        # empty. A stored item can also be None: _size identifies occupancy.
        self._items = [None] * 4
        self._front = 0
        self._size = 0

    def is_empty(self):
        # Checking the stored count is O(1), even if an item is None.
        return self._size == 0

    def length(self):
        return self._size

    def _grow(self):
        # Called when full. A resize takes O(n), but doubling the capacity
        # spreads that cost across many insertions: amortized O(1) per insertion.
        old_items = self._items
        self._items = [None] * (2 * len(old_items))
        # The old items may wrap around the end of the array. Copy them in
        # logical front-to-back order, starting at index 0 in the new array.
        # For example, [B, C, _, A] with front 3 holds items in order A, B, C.
        for i in range(self._size):
            self._items[i] = old_items[(self._front + i) % len(old_items)]
        self._front = 0

    def insertAtFront(self, item):
        # Grow before inserting if there are no free slots.
        if self._size == len(self._items):
            self._grow()
        # Move one slot left. Modulo wraps index -1 to the last array slot;
        # no existing items need to be shifted.
        self._front = (self._front - 1) % len(self._items)
        self._items[self._front] = item
        self._size += 1

    def insertAtEnd(self, item):
        if self._size == len(self._items):
            self._grow()
        # The free slot after the last item is _size positions from the front.
        # Modulo wraps that position back to the start when needed.
        index = (self._front + self._size) % len(self._items)
        self._items[index] = item
        self._size += 1

    def deleteAtFront(self):
        # There is no item to remove when the deque is empty.
        if self.is_empty():
            raise IndexError("Queue is Empty")
        item = self._items[self._front]
        # Clear the slot to release its reference, then advance the front
        # without shifting the remaining items. Both operations are O(1).
        self._items[self._front] = None
        self._front = (self._front + 1) % len(self._items)
        self._size -= 1
        return item

    def deleteAtEnd(self):
        if self.is_empty():
            raise IndexError("Queue is Empty")
        # The last item is _size - 1 positions from the front.
        index = (self._front + self._size - 1) % len(self._items)
        item = self._items[index]
        # Clearing the back slot needs no front movement or item shifting.
        self._items[index] = None
        self._size -= 1
        return item

    def peekStart(self):
        # Peeking returns an item without removing it; the index lookup is O(1).
        if self.is_empty():
            raise IndexError("Queue is Empty")
        return self._items[self._front]

    def peekEnd(self):
        if self.is_empty():
            raise IndexError("Queue is Empty")
        # Use the same wrapped last-item index as deleteAtEnd.
        return self._items[(self._front + self._size - 1) % len(self._items)]

    def all(self):
        # Read from front to back even when the items wrap around. This creates
        # a shallow copy in O(n) time and space: mutable items are still shared.
        return [
            self._items[(self._front + i) % len(self._items)]
            for i in range(self._size)
        ]
