class Node:
    def __init__(self,value):
        self.value=value
        self.next=None

class linked_list:
    def __init__(self):
        self.head=None
        self.tail=None

    def insert(self,value):
        new_node=Node(value)


        if self.head is None:
            self.head=new_node
            self.tail=new_node
        else:
            self.tail.next=new_node
            self.tail=new_node
    def display(self):
        if self.head is None:
            print('linked list isd empty')
        else:
            current=self.head
            while current is not None:
                print(current.value, end='->')
                current=current.next
           

l1=linked_list()
l1.insert(10)                
l1.insert(20)                
l1.insert(30)                
l1.insert(40)                
l1.insert(50)  
l1.display()              
