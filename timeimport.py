from time import sleep
def print_items(list):
    for items in list:
        sleep(2)
        print(items)
obj=print_items([1,2,3,4,5])
print(obj)
