palindroms=[]

'''max 998001
max palindrom 997799

a,b zwischen 100 und 999
a*b = palindrom
'''
for i in range(997799,900009, -1):
    if str(i) == str(i)[::-1]:
        for j in range(100,999):
        
            if i%j == 0 and 1000> i//j > 99:
                palindroms.append([j,i//j])
            
print(palindroms)