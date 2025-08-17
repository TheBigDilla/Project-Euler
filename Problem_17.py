#count all the letters in the numbers from 1 - 1000

from num2words import num2words as n2w


def main():
    
    print(num_to_words(1000))
    
def num_to_words(end):
    sum = 0
    
    for num in range(1, end + 1):
        num_word = n2w(num)
        num_word = num_word.replace(" ", "").replace("-", "")
        
        sum += len(num_word)
    
    return sum
    
    
if __name__ == "__main__":
    main()