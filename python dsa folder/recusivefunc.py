def max(items):
    if len(items) == 1:
        return items[0]
    sub_items = max(items[1: ])
    if items[0] > sub_items:
        return items[0]
    else:
        return sub_items
obj = max([12,34,45,66])
print(obj)


    
    
        
    
    
            
            