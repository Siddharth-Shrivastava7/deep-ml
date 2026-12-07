def distance(a, b):
    # a, b: points as lists, e.g. [0, 0] and [3, 4]
    # return how far apart they are 
    d = len(a) 
    dis = 0
    for i in range(d): 
        sum_sq = (a[i] - b[i])**2
        dis += sum_sq 
    dis = dis**(1/2)
    return dis 

