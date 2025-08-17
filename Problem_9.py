#pythogarean triplet
# a < b < c
#a^2 + b^2 = c^2
#a + b + c = 1000
#find a*b*c

import math

def main():
    
    print(pythogarean_triple())


def pythogarean_triple():
    
    #c max 500
    #c min 350?
    #finden aller natürlichen pyth triple
    triple = []
    
    for c in range(350,500):
        for b in range(1,c):
            a = math.sqrt(c**2 - b**2)
            if a == int(a) and a<b:
                triple.append([a,b,c])
                
    for triple in triple:
        if triple[0] + triple[1] + triple[2] == 1000:
            #print("triple gefunden")
            pyth_triple = triple
            sum_pyth_triple = pyth_triple[0] * pyth_triple[1] * pyth_triple[2]
                
    #print(triple)            
        
    return sum_pyth_triple
    
    
    
if __name__ == '__main__':
    main()