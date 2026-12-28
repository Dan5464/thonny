import random

attempts = 0
grid = []

#function to create a grid
def create_grid():
    for i in range(5):
        row = []
        for j in range(5):
            row.append["_"]
        grid.append[row]
    return grid

#randomly place the treasure
def place_treasure():
    row = random.randint(0,4)
    column = random.randint(0,4)
    return row,column
    
        
        