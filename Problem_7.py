#find the 10.001st prime number
from sympy import *

def main():
    print(prime_finder(10001))
    
def prime_finder(end):
    cnt_primes = 0
    i = 0
    current_prime=0
    
    while cnt_primes < end:
        if isprime(i):
            cnt_primes += 1
            current_prime = i    
        i+=1
        
    return current_prime
            
    
    

if __name__ == '__main__':
    main()