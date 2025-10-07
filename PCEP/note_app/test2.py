class QueueError(IndexError):#error class 
    pass 
#class
class Queue:
    def __init__(self):

        #we are making a list 
        
        self.queue=[]
        #fifo first in 
    def put(self,element) :
        self.queue.insert(0,element)   

#first out muss have return value 

    def get(self):
        if not self.queue:
            raise QueueError("the queue is empty")
        return self.queue.pop()   


        #now time to mack object 
q=Queue()    
q.put(1)
q.put("umair")

print (q.get())
print (q.get())
print(q.queue==[])
try:
    q.get()
except QueueError:
    print("Queue error")  # خروجی: Queue error