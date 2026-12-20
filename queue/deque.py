class DeQueue:
    def __init__(self):
        self.queue_list = []

    def is_empty(self):
        return len(self.queue_list) == 0

    def length(self):
        return len(self.queue_list)

    def insertAtEnd(self, item):
        self.queue_list.append(item)

    def insertAtFront(self, item):
        self.queue_list.insert(0, item)

    def deleteAtFront(self):
        if self.is_empty():
            raise Exception("Queue is Empty")
        else:
            return self.queue_list.pop(0)

    def deleteAtEnd(self):
        if self.is_empty():
            raise Exception("Queue is Empty")
        else:
            return self.queue_list.pop()

    def peekStart(self):
        if self.is_empty():
            raise Exception("Queue is Empty")
        else:
            return self.queue_list[0]

    def peekEnd(self):
        if self.is_empty():
            raise Exception("Queue is Empty")
        else:
            return self.queue_list[-1]

    def all(self):
        # Copying n items takes O(n) time and space; returning the original is O(1)
        # but exposes the internal container to modification.
        # Previously: return self.queue_list
        return list(self.queue_list)


if __name__ == "__main__":
    my_queque = DeQueue()
    # my_queque.pop()
    my_queque.insertAtEnd(1)
    my_queque.insertAtEnd(2)
    my_queque.insertAtEnd(3)
    print(my_queque.all())
    print(my_queque.peekStart())
    my_queque.deleteAtFront()
    print(my_queque.all())
    my_queque.insertAtFront(4)
    my_queque.deleteAtEnd()
    print(my_queque.all())

    print(my_queque.peekStart())
    print(my_queque.peekEnd())
    print(my_queque.all())
