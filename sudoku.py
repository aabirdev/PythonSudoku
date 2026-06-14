import random

rows = 3
cols = 3

sudoku = [[0 for _ in range(cols)] for _ in range(rows)]


def display_grid():

    for i in range(rows):       
        print("|\t", end="")
        for j in range(cols):
            print(f"{sudoku[i][j]}\t", end="")
        print("|", end="")
        print("\n")


def set_grid():
    print("Generated some random filled in values in the grid!", end="\n\n")
    for i in range(rows):
        pos1 = random.randint(0,cols-1)
        val = random.randint(1,9)
        #print(f"Row: {i}, Column: {pos1}, Value: {val}")
        sudoku[i][pos1] = val
        while col_backward_check(val, i, pos1) or col_forward_check(val, i, pos1) or row_up_check(val, i, pos1) or row_down_check(val, i, pos1):
            val = random.randint(1,9)
            sudoku[i][pos1] = val 

def solve():
    for i in range(rows):
        for j in range(cols):
            #print(f"Current Position: [{i},{j}] Value: {sudoku[i][j]} \n")
            if sudoku[i][j] == 0:
                better_check(sudoku[i][j], i, j)

def better_check(value, row, column):
     #print(f"Before Random Value: {value} \n")
     value = random.randint(1,9)
     sudoku[row][column] = value
     #print(f"After Random Value: {value} at position [{row},{column}] \n")

     while col_backward_check(value, row, column) or col_forward_check(value, row, column) or row_up_check(value, row, column) or row_down_check(value, row, column):
         #print(f"Changed {value} at position [{row}, {column}]")
         value = random.randint(1,9)
         sudoku[row][column] = value
         


def check(value, row, column):
        print(f"Before Random Value: {value} \n")
        value = random.randint(1,9)
        print(f"After Random Value: {value} at position [{row},{column}] \n")

        #Column (Left-Right) Check
        if column == 0:
            print(f"Running column {column} check")
            while value == sudoku[row][column+1] or value == sudoku[row][column+2]:
                value = random.randint(1,9)
                print(f"Set {value} at [{row}, {column}]")

        elif column == 1:
            print(f"Running column {column} check")
            while value == sudoku[row][column+1] or value == sudoku[row][column-1]:
                value = random.randint(1,9)
                print(f"Set {value} at [{row}, {column}]")

        elif column == 2:
            print(f"Running column {column} check")
            while value == sudoku[row][column-1] or value == sudoku[row][column-2]:
                value = random.randint(1,9)
                print(f"Set {value} at [{row}, {column}]")

        #Row (Up-Down) Check
        elif row == 0:
            print(f"Running row {row} check")
            while value == sudoku[row+1][column] or value == sudoku[row+1][column]:
                value = random.randint(1,9)
                print(f"Set {value} at [{row}, {column}]")

        elif row == 1:
            print(f"Running row {row} check")
            while value == sudoku[row-1][column] or value == sudoku[row+1][column]:
                value = random.randint(1,9)
                print(f"Set {value} at [{row}, {column}]")

        elif row == 2:
            print(f"Running row {row} check")
            while value == sudoku[row-1][column] or value == sudoku[row-2][column]:
                value = random.randint(1,9)
                print(f"Set {value} at [{row}, {column}]")

        sudoku[row][column] = value

def col_backward_check(val, r, col):
    flag = False
    if col > 0:
        for i in range(col-1, -1, -1):
            if val == sudoku[r][i]:
                flag = True
    return flag

def col_forward_check(val, r, col):
    flag = False
    if col < cols-1:
        for i in range(col+1, cols, 1):
            if val == sudoku[r][i]:
                flag = True
    return flag

def row_up_check(val, ro, c):
    flag = False
    if ro > 0:
        for i in range(ro-1, -1, -1):
            if val == sudoku[i][c]:
                flag = True
    return flag

def row_down_check(val, ro, c):
    flag = False
    if ro < rows-1:
        for i in range(ro+1, rows, 1):
            if val == sudoku[i][c]:
                flag = True
    return flag


def main():
    set_grid()
    display_grid()
    print("\n")
    solve()
    display_grid()



if __name__ == '__main__':
    rows = int(input("Enter the size of your Sudoku grid: "))
    cols = rows
    sudoku = sudoku = [[0 for _ in range(cols)] for _ in range(rows)]
    main()

