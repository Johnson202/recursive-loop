def counting_down_recursively(n):
    print(n)
    if n == 0:
        return
    return counting_down_recursively(n-1)

# counting_down_recursively(10)
# print("\n"*3)

def counting_up_recursively(pos, n):
    print(pos)
    if pos == n:
        return
    return counting_up_recursively(pos+1, n)

# counting_up_recursively(0, 10)

def counting_up_recursively_modified(n):
    if n < 0:
        return
    counting_up_recursively_modified(n-1)
    print(n)
    
counting_up_recursively_modified(10)
    