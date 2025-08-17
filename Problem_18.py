#Find the maximum total from top to bottom of the triangle below:

def main():
    print(largest_path())
    

def largest_path():

    triangle = []
    rows = 0

    with open("problem18.txt","r") as file:
        for line in file:
            rows += 1
            list_line = str(line).strip().split(" ")
            
            #wandelt die str Line in eine Liste von int um
            #statt einer zusätzlichen for Schleife für die Umwandlung
            triangle.append(list(map(int, list_line)))
    
    #for row in triangle:
        #print(row)
    
    cols = rows
    
    for row in range(rows - 2, -1, -1):
        for col in range(len(triangle[row])):
            #print(f"element {row} {col} = {triangle[row][col]}")
            
            left = triangle[row+1][col]
            right = triangle[row+1][col+1] 
            
            triangle[row][col] += max(left, right)   
        cols -= 1

    for row in triangle:
        print(row)        

    return triangle[0][0]


if __name__ == "__main__":
    main()