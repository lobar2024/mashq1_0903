def most_common(lst):
    max_count = 0
    element = None
    
    for i in lst:
        count = lst.count(i)
        if count > max_count:
            max_count = count
            element = i
            
    return element

# misol
print(most_common([1,2,3,2,4,2,5]))
