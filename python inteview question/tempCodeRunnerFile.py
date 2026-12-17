
        smaller = y
    else:
        smaller = y
        
    for i in range(1, smaller+1):
        if(x%i==0) and (y%i==0):
            hcf = i
            
    return hcf