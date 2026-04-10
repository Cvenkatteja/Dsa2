class Node:
    def __init__(self,data):
        self.perv = None
        self.data = data
        self.next = None

class doublyLinkedList:
    def __init__(self):
        self.head =None

    def insert_begin(self, data):
        new_node =Node(data)

        if self .head:
            self.head.prev =new_node
            new_node.next =self.head

        self .head =new_node

    def insert_end(self, data):
        new_node =Node(data)

        if self.head is None:
            self.head = new_node
            return
        temp =self.head

    
          
        
                
