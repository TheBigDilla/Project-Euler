#begin by sorting it into alphabetical order. 
#Then working out the alphabetical value for each name, 
#multiply this value by its alphabetical position in the list to obtain a name score.

#What is the total of all the name scores in the file


def main():
    
    file_to_list = convert_file("problem22.txt")
    #print(file_to_list)
    score_names = count_scores(file_to_list)
    print(score_names)
    
    
def convert_file(filename):
    
    with open(filename,"r") as file:
        for line in file:
            list_line = line.strip().split(",")
            
        names = []    
        for name in list_line:
            cleaned_name = name.strip('"')
            names.append(cleaned_name)   
    names.sort()       
    
    return names


def count_scores(list_names):
    
    high_score = 0
    i = 1
    
    for name in list_names:
        high_score += score_name(name, i)
        i += 1
    
    return high_score
    
    
def score_name(name, place):
    alphabet_score = 0
    place_score = place
    
    for char in name.lower():
        alphabet_score += ord(char) - 96
    
    
    return alphabet_score*place_score


if __name__ == "__main__":
    main()
    