def average_valid_measurements(values):
    total = 0
    count = 0
    
    for v in values:
        if v is not None:
            if type(v) == int or type(v) == float:
                total = total + float(v)
                count = count + 1
    
    if count == 0:
        return 0
    
    return total / count
