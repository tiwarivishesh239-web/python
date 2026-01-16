#yeild = yeild is a keyword in python used inside a function

# it return one value at a time instead of all value(return = gives all value at a time) and also store value in memory

def even_generator(limit):
    for i in range(2, limit + 1,2):
        yield i        #used in place of return
        
for num in even_generator(10):
    print(num)        