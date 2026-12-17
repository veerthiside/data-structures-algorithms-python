# Q2. Write a function in python that checks if paranthesis in the string are balanced or not. 
# Possible parantheses are "{}',"()" or "[]". Use Stack class from the tutorial.

# is_balanced("({a+b})")     --> True
# is_balanced("))((a+b}{")   --> False
# is_balanced("((a+b))")     --> True
# is_balanced("))")          --> False
# is_balanced("[a+b]*(x+2y)*{gg+kk}") --> True

from collections import deque

class Stack:
    def __init__(self):
        self.container = deque()

    def push(self, value):
        self.container.append(value)

    def pop(self):
        return self.container.pop()

    def peek(self):
        return self.container[-1]

    def is_empty(self):
        return len(self.container) == 0

    def size(self):
        return len(self.container)

def is_balanced(string):
    box = Stack()
    closer_opener = { ')': '(', ']': '[', '}':'{' }
    for char in string:
        if char in "([{":
            box.push(char)
        elif char in closer_opener:
            # print(closer_opener[char])
            if box.is_empty():
                # print("Stack is empty!")
                return False
            elif closer_opener[char] == box.peek():
                box.pop()
                # print(f"{closer_opener[char]}{char} is removed!")
            else:
                # print(f"Wrong char on top for {char}!")
                return False
    # if box.is_empty():
    #     return True 
    # else:
    #     return False
    return box.is_empty()
    
    

if __name__ == '__main__':
    print(is_balanced("[a+b]*(x+2y)*{gg+kk}"))
    print(is_balanced('(('))
    print(is_balanced("))"))
    print(is_balanced("(]"))
    print(is_balanced("{[]}"))
    print(is_balanced("({a+b})"))
    print(is_balanced("))((a+b}{"))
    print(is_balanced("((a+b))"))
    print(is_balanced("))"))
    print(is_balanced("[a+b]*(x+2y)*{gg+kk}"))
