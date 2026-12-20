from collections import deque


class Queue:
    def __init__(self):
        # Previously: self.queue_list = []
        self.queue_list = deque()

    def is_empty(self):
        return len(self.queue_list) == 0

    def length(self):
        return len(self.queue_list)

    def insert(self, item):
        self.queue_list.append(item)

    def delete(self):
        if self.is_empty():
            raise Exception("Queue is Empty")
        else:
            # list.pop(0) is O(n) because it shifts items; deque.popleft() is O(1).
            # Previously, with a list: return self.queue_list.pop(0)
            return self.queue_list.popleft()

    def peek(self):
        if self.is_empty():
            raise Exception("Queue is Empty")
        else:
            return self.queue_list[0]

    def all(self):
        # Copying n items takes O(n) time and space; returning the original is O(1)
        # but exposes the internal container to modification.
        # Previously: return self.queue_list
        return list(self.queue_list)


if __name__ == "__main__":
    my_queque = Queue()
    # my_queque.pop()
    my_queque.insert(1)
    my_queque.insert(2)
    my_queque.insert(3)
    print(my_queque.all())
    print(my_queque.peek())
    my_queque.delete()
    print(my_queque.all())
    my_queque.insert(4)
    print(my_queque.all())
