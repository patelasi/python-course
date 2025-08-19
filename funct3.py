#write a recursive fuct to calculate sum of the first n natural number

def calc_sum(n):
    if (n == 0):
        return 0
    print(n)
    return calc_sum(n-1) + n
    
print("sum=",calc_sum(5))