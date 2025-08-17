#difference between sum squared 100 numbers and sum and the squared 100 numbers

def main():

    dif = sum_squared(100) - squared(100)
    print(dif)
    
    
def squared(end):
    sum=0
    for i in range(1,end+1):
        sum += i**2
    
    return sum



def sum_squared(end):
    sum = 0
    for i in range(1,end+1):
        sum += i
        
    sum = sum **2
    return sum

if __name__ == '__main__':
    main()