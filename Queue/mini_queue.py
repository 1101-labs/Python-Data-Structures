

class Node:
    def __init__(self, data):

        self.data = data
        self.next = None


class MiniQueue:

    def __init__(self):

        self.front = None
        self.rear = None
        self.size = 0

    def enqueue(self, value):
        new_node = Node(value)

        if self.rear is None:

            self.rear = self.front = new_node

        else:
            self.rear.next = new_node
            self.rear = new_node


        self.size += 1


    def dequeue(self):
        
        if self.front is None:
            print('Queue is empty')

            return
           
        front_data = self.front.data

        self.front = self.front.next


        if self.front is None:
            self.rear = None

        self.size -= 1
        return front_data


    def __len__(self):
        return self.size

    def peek(self):
        if self.front is None:
            print('Queue is empty')

        else:
            
            print(self.front.data)


    def is_empty(self):
        return self.size == 0




def main():

    while True:
        print("""

            1. Enqueue
            2. Dequeue
            3. Find length
            4. Is empty?
            5. Peek
            6. Exit

            """)
        
        try:
            choice = int(input("Enter choice: "))
        
        except ValueError:
            print("Only enter numbers 1-5")
            continue

        if choice == 1:
            try:
                value = int(input("Enter value: "))
                queue.enqueue(value)
            except ValueError:
                print("Only enter numbers 1-5")
                continue

        elif choice == 2:
            queue.dequeue()

        elif choice == 3:
            print(f"Length: {queue.__len__()}")

        elif choice == 4:
            print(f"{queue.is_empty()}")

        elif choice == 5:
            queue.peek()

        elif choice == 6:
            break

        else:
            print("Only enter number 1-5")


queue = MiniQueue()


if __name__ == "__main__":

    main()





