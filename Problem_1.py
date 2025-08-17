import math

def main():
    print(multiples())
    
def multiples(): 
    
    multiple = 0
    
    for i in range(1,1000):
        if i%3 == 0 or i%5 == 0:
            multiple += i
            
    return multiple      
    
if __name__ == "__main__":
    main()