from collections import deque
from data import graph
search_queue= deque()
search_queue += graph["you"]

while search_queue:
    person = search_queue.popleft()
    if person_is_a_seller(person):
        print("is a mango seller")
        return True
    else:
        search_queue += graph[person]
        return False
   
    
