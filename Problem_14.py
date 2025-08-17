def main():
    
    print(longest_collatz())
    
def longest_collatz():
    #collatz sequence
    #n -> n/2 (n even)
    #n -> 3n+1 (n odd)
    
    max_len = (0, 0)
    cache = {1: 1}
    
    #abbrechen wenn sequenz n bei 1 landet
    #länge der sequenz len_seq ausgeben
    for n_start in range(2, 1_000_000):
        n = n_start
        len_seq = 0
        #print("n ", n)
        
        while n != 1:
            if n in cache:
                len_seq += cache[n]
                break
            
            else:
                if n%2 == 0:
                    n //= 2
                else:
                    n = 3*n+1    
                len_seq += 1
                
        cache[n_start] = len_seq  
        
        if max_len[1] < len_seq:
            max_len = n_start, len_seq
        #print("max leng", max_len)
        
    
    return max_len

if __name__ == '__main__':
    main()