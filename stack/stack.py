class Stack:
    def __init__(self):
        self.stack_list = []

    def is_empty(self):
        return len(self.stack_list) == 0

    def length(self):
        return len(self.stack_list)

    def push(self, item):
        self.stack_list.append(item)

    def pop(self):
        if self.is_empty():
            raise Exception("Stack is Empty")
        else:
            return self.stack_list.pop()

    def peek(self):
        if self.is_empty():
            raise Exception("Stack is Empty")
        else:
            return self.stack_list[-1]

    def all(self):
        return self.stack_list


if __name__ == "__main__":
    my_stack = Stack()
    # my_stack.pop()
    my_stack.push(1)
    my_stack.push(2)
    my_stack.push(3)
    print(my_stack.all())
    print(my_stack.peek())
    my_stack.pop()
    print(my_stack.all())
    print(my_stack.stack_list.append(4))
    print(my_stack.all())
