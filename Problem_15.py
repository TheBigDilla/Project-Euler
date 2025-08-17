import numpy as np

def main():
    print(cnt_path(21))
    
def cnt_path(size):
    #how many paths, only move to the right and down, are to the bottom right corner
    #grid 20x20
    grid = np.zeros((size,size), dtype=int)
    
    for i in range(size):
        grid[0,i]=1
        grid[i,0]=1
        
    #print(grid)
    
    for i in range(1,size):
        for j in range(1,size):
            grid[i,j]=grid[i-1,j] + grid[i,j-1]
    
    #print(grid)
    return grid[size-1, size-1]
    
    
if __name__ == '__main__':
    main()