#first triangle number with 500 divisors

def main():
    
    print(triangle_number())
    
def triangle_number():
    # nth triangle number = n*(n+1)/2  
      
    # nth triangle number
    n = 10000
    cnt_divisor = 1
    
    while cnt_divisor <= 500:
        prim_divisor = {}
        i = 2
        cnt_divisor = 1
        trian_num = int(n*(n+1)/2)
        curr_trian_num = trian_num
        
        while i * i <= curr_trian_num:     
            if curr_trian_num % i == 0:    
                if i not in prim_divisor:
                    prim_divisor[i]=1
                    
                prim_divisor[i]+= 1    
                curr_trian_num //= i       
                    
            else:
                i += 1              
        if curr_trian_num > 1:             
            if curr_trian_num not in prim_divisor:
                prim_divisor[curr_trian_num] = 1
                
            prim_divisor[curr_trian_num] += 1
            
        #print("triangle number" , trian_num)
        #print("prim factors", prim_divisor)
           
            
        #count divisors =  (count prim1 + 1)(count prim2 + 1)
        for prim in prim_divisor:
            cnt_divisor *= prim_divisor[prim]

        n += 1
        #print("count divisors", cnt_divisor) 
    
    return n, trian_num, cnt_divisor



if __name__ == '__main__':
    main()