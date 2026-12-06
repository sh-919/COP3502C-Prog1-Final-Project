import math,random,pygame

"""
This was adapted from a GeeksforGeeks article "Program for Sudoku Generator" by Aarti_Rathi and Ankur Trisal
https://www.geeksforgeeks.org/program-sudoku-generator/

"""

class SudokuGenerator:
    '''
	create a sudoku board - initialize class variables and set up the 2D board
	This should initialize:
	self.row_length		- the length of each row
	self.removed_cells	- the total number of cells to be removed
	self.board			- a 2D list of ints to represent the board
	self.box_length		- the square root of row_length

	Parameters:
    row_length is the number of rows/columns of the board (always 9 for this project)
    removed_cells is an integer value - the number of cells to be removed

	Return:
	None
    '''
    def __init__(self, row_length, removed_cells): # Sarah K.
        self.row_length = row_length
        self.removed_cells = removed_cells
        self.board = [[0 for i in range(self.row_length)] for i in range(self.row_length)]
        self.box_length = int(math.sqrt(self.row_length))

    '''
	Returns a 2D python list of numbers which represents the board

	Parameters: None
	Return: list[list]
    '''
    def get_board(self): # Sarah K.
        return self.board

    '''
	Displays the board to the console
    This is not strictly required, but it may be useful for debugging purposes

	Parameters: None
	Return: None
    '''
    def print_board(self):
        for row in self.board:
            print("".join(str(num) for num in row))

    '''
	Determines if num is contained in the specified row (horizontal) of the board
    If num is already in the specified row, return False. Otherwise, return True

	Parameters:
	row is the index of the row we are checking
	num is the value we are looking for in the row
	
	Return: boolean
    '''
    def valid_in_row(self, row, num): # Sarah K.
        for i in range(0, self.row_length):
            if self.board[row][i] == num:
                return False
        return True

    '''
	Determines if num is contained in the specified column (vertical) of the board
    If num is already in the specified col, return False. Otherwise, return True

	Parameters:
	col is the index of the column we are checking
	num is the value we are looking for in the column
	
	Return: boolean
    '''
    def valid_in_col(self, col, num): # Sarah K.
        for i in range(0, self.row_length):
            if self.board[i][col] == num:
                return False
        return True

    '''
	Determines if num is contained in the 3x3 box specified on the board
    If num is in the specified box starting at (row_start, col_start), return False.
    Otherwise, return True

	Parameters:
	row_start and col_start are the starting indices of the box to check
	i.e. the box is from (row_start, col_start) to (row_start+2, col_start+2)
	num is the value we are looking for in the box

	Return: boolean
    '''
    def valid_in_box(self, row_start, col_start, num): # Sarah K.
        for i in range(0, 3):
            for j in range(0, 3):
                if self.board[row_start + i][col_start + j] == num:
                    return False
        return True
    '''
    Determines if it is valid to enter num at (row, col) in the board
    This is done by checking that num is unused in the appropriate, row, column, and box

	Parameters:
	row and col are the row index and col index of the cell to check in the board
	num is the value to test if it is safe to enter in this cell

	Return: boolean
    '''
    def is_valid(self, row, col, num): # Sarah K.
        if row < 3:
            box_row_start = 0
        elif row < 6:
            box_row_start = 3
        else:
            box_row_start = 6
        if col < 3:
            box_col_start = 0
        elif col < 6:   
            box_col_start = 3
        else:
            box_col_start = 6  
        if self.valid_in_row(row, num) and self.valid_in_col(col, num) and self.valid_in_box(box_row_start, box_col_start, num):
            return True
        return False

    '''
    Fills the specified 3x3 box with values
    For each position, generates a random digit which has not yet been used in the box

	Parameters:
	row_start and col_start are the starting indices of the box to check
	i.e. the box is from (row_start, col_start) to (row_start+2, col_start+2)

	Return: None
    '''
    def fill_box(self, row_start, col_start): # Sara H.
        box_size = int(self.box_length)
        for i in range(box_size):
            for j in range(box_size):
                while True:
                    num = random.randint(1, self.row_length)  
                    if self.valid_in_box(row_start, col_start, num):
                        self.board[row_start + i][col_start + j] = num
                        break
    
    '''
    Fills the three boxes along the main diagonal of the board
    These are the boxes which start at (0,0), (3,3), and (6,6)

	Parameters: None
	Return: None
    '''
    def fill_diagonal(self): # Sara H.
        box_size = int(self.box_length)
        for i in range(0, self.row_length, box_size):
            self.fill_box(i, i)

    '''
    DO NOT CHANGE
    Provided for students
    Fills the remaining cells of the board
    Should be called after the diagonal boxes have been filled
	
	Parameters:
	row, col specify the coordinates of the first empty (0) cell

	Return:
	boolean (whether or not we could solve the board)
    '''
    def fill_remaining(self, row, col):
        if (col >= self.row_length and row < self.row_length - 1):
            row += 1
            col = 0
        if row >= self.row_length and col >= self.row_length:
            return True
        if row < self.box_length:
            if col < self.box_length:
                col = self.box_length
        elif row < self.row_length - self.box_length:
            if col == int(row // self.box_length * self.box_length):
                col += self.box_length
        else:
            if col == self.row_length - self.box_length:
                row += 1
                col = 0
                if row >= self.row_length:
                    return True
        
        for num in range(1, self.row_length + 1):
            if self.is_valid(row, col, num):
                self.board[row][col] = num
                if self.fill_remaining(row, col + 1):
                    return True
                self.board[row][col] = 0
        return False

    '''
    DO NOT CHANGE
    Provided for students
    Constructs a solution by calling fill_diagonal and fill_remaining

	Parameters: None
	Return: None
    '''
    def fill_values(self):
        self.fill_diagonal()
        self.fill_remaining(0, self.box_length)

    '''
    Removes the appropriate number of cells from the board
    This is done by setting some values to 0
    Should be called after the entire solution has been constructed
    i.e. after fill_values has been called
    
    NOTE: Be careful not to 'remove' the same cell multiple times
    i.e. if a cell is already 0, it cannot be removed again

	Parameters: None
	Return: None
    '''
    def remove_cells(self): # Sarah K.
        removed = False
        for i in range(0, self.removed_cells):
            while removed == False:
                row = random.randint(0, self.row_length - 1)
                col = random.randint(0, self.row_length - 1)
                if self.board[row][col] != 0:
                    self.board[row][col] = 0
                    removed = True
            removed = False

class Cell:
    def __init__(self, value, row, col, screen): # Eva B.
        self.value = value
        self.row = row
        self.col = col
        self.screen = screen
        self.sketched_value = 0
        self.selected = False
        self.editable = (value == 0)

    def set_cell_value(self, value): # Eva B.
        self.value = value

    def set_sketched_value(self, value): # Eva B.
        self.sketched_value = value

    def draw(self): # Rachel A.
        cell_size = 60
        x = self.col * cell_size
        y = self.row * cell_size
        try:
            number_font = pygame.font.Font("PressStart2P.ttf", 20)
            sketch_font = pygame.font.Font("PressStart2P.ttf", 15)
        except FileNotFoundError:
            number_font = pygame.font.Font(None, 45)
            sketch_font = pygame.font.Font(None, 30)
        if self.value != 0:
            color = (124, 95, 173) if self.editable else (255, 255, 255)
            text = number_font.render(str(self.value), True, color)
            text_rect = text.get_rect(center=(x + cell_size // 2, y + cell_size // 2))
            self.screen.blit(text, text_rect)
        elif self.sketched_value != 0:
            text = sketch_font.render(str(self.sketched_value), True, (162, 135, 173))
            self.screen.blit(text, (x + 6, y + 6))
        if self.selected:
            pygame.draw.rect(self.screen, (255, 0, 0), (x, y, cell_size, cell_size), 3)





class Board:
    def __init__(self, width, height, screen, difficulty): # Rachel A.
        self.width = width
        self.height = height
        self.screen = screen
        self.difficulty = difficulty
        self.rows = 9
        self.cols = 9
        self.board_height = 540

        diff_set = {"easy": 30, "medium": 40, "hard": 50}
        self.removed_cells = diff_set.get(difficulty, 30)
        self.original_board = generate_sudoku(9, self.removed_cells)
        self.board = [row[:] for row in self.original_board]
        self.cells = [[Cell(self.board[r][c], r, c, screen) for c in range(9)] for r in range(9)]
        self.selected = None

    def draw(self): # Rachel A.
        cell_size = 60
        for i in range(10):
            line_width = 4 if i % 3 == 0 else 1
            pygame.draw.line(self.screen, (0, 0, 0), (0, i * cell_size), (self.width, i * cell_size), line_width)
            pygame.draw.line(self.screen, (0, 0, 0), (i * cell_size, 0), (i * cell_size, self.board_height), line_width)
        for row in self.cells:
            for cell in row:
                cell.draw()

    def select(self, row, col): # Sara H.
        if 0 <= row < self.rows and 0 <= col < self.cols:
            if self.selected is not None:
                prev_r, prev_c = self.selected
                if self.cells[prev_r][prev_c] is not None and hasattr(self.cells[prev_r][prev_c], "selected"):
                    self.cells[prev_r][prev_c].selected = False
            self.selected = (row, col)
            if self.cells[row][col] is not None and hasattr(self.cells[row][col], "selected"):
                self.cells[row][col].selected = True

    def click(self, x, y): # Sara H.
        if 0 <= x < self.width and 0 <= y < self.board_height:
            cell_width = self.width / self.cols
            cell_height = self.board_height / self.rows
            col = int(x // cell_width)
            row = int(y // cell_height)
            if 0 <= row < self.rows and 0 <= col < self.cols:
                return (row, col)
        return None

    def clear(self): # Sara H.
        if self.selected is None:
            return
        row, col = self.selected
        if self.original_board[row][col] == 0:
            cell = self.cells[row][col]
            if cell is not None:
                cell.set_cell_value(0)
                cell.set_sketched_value(0)
            self.board[row][col] = 0

    def sketch(self, value): # Rachel A.
        if self.selected is None:
            return
        row, col = self.selected
        cell = self.cells[row][col]
        if cell.editable:
            cell.set_sketched_value(value)

    def place_number(self, value): # Eva B.
        if self.selected is None:
            return
        row, col = self.selected
        cell = self.cells[row][col]

        if cell.editable:
            cell.set_cell_value(value)
            cell.set_sketched_value(0)
            self.board[row][col] = value

    def reset_to_original(self): # Eva B.
        for r in range(self.rows):
            for c in range(self.cols):
                self.cells[r][c].set_cell_value(self.original_board[r][c])
                self.cells[r][c].set_sketched_value(0)
        self.board = [row[:] for row in self.original_board]

    def is_full(self): # Eva B.
        for row in self.board:
            for value in row:
                if value == 0:
                    return False
        return True

    def update_board(self): # Sara H.
        self.board = [
            [
                self.cells[r][c].value if self.cells[r][c] is not None else self.board[r][c]
                for c in range(self.cols)
            ]
            for r in range(self.rows)
        ]

    def find_empty(self): # Eva B.
        for r in range(self.rows):
            for c in range(self.cols):
                if self.board[r][c] == 0:
                    return (r, c)
        return None

    def check_board(self): # Sara H.
        self.update_board()
        valid_set = set(range(1, 10))
        for r in range(self.rows):
            if set(self.board[r]) != valid_set:
                return False
        for c in range(self.cols):
            col_values = {self.board[r][c] for r in range(self.rows)}
            if col_values != valid_set:
                return False
        for box_r in range(0, self.rows, 3):
            for box_c in range(0, self.cols, 3):
                box_values = {
                    self.board[r][c]
                    for r in range(box_r, box_r + 3)
                    for c in range(box_c, box_c + 3)
                }
                if box_values != valid_set:
                    return False
        return True





'''
DO NOT CHANGE
Provided for students
Given a number of rows and number of cells to remove, this function:
1. creates a SudokuGenerator
2. fills its values and saves this as the solved state
3. removes the appropriate number of cells
4. returns the representative 2D Python Lists of the board and solution

Parameters:
size is the number of rows/columns of the board (9 for this project)
removed is the number of cells to clear (set to 0)

Return: list[list] (a 2D Python list to represent the board)
'''
def generate_sudoku(size, removed):
    sudoku = SudokuGenerator(size, removed)
    sudoku.fill_values()
    board = sudoku.get_board()
    sudoku.remove_cells()
    board = sudoku.get_board()
    return board
