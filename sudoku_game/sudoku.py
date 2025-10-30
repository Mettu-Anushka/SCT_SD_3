import tkinter as tk
from tkinter import messagebox

def is_valid(grid, row, col, num):
    """Check if placing num in grid[row][col] is valid."""
    # Check row
    for x in range(9):
        if grid[row][x] == num:
            return False
    # Check column
    for x in range(9):
        if grid[x][col] == num:
            return False
    # Check 3x3 box
    start_row = row - row % 3
    start_col = col - col % 3
    for i in range(3):
        for j in range(3):
            if grid[start_row + i][start_col + j] == num:
                return False
    return True

def solve_sudoku(grid):
    """Solve the Sudoku puzzle using backtracking."""
    for row in range(9):
        for col in range(9):
            if grid[row][col] == 0:
                for num in range(1, 10):
                    if is_valid(grid, row, col, num):
                        grid[row][col] = num
                        if solve_sudoku(grid):
                            return True
                        grid[row][col] = 0
                return False
    return True

def get_grid_from_entries():
    grid = []
    for i in range(9):
        row = []
        for j in range(9):
            val = entries[i][j].get()
            if val == '':
                row.append(0)
            else:
                try:
                    row.append(int(val))
                except:
                    messagebox.showerror("Error", "Invalid input! Enter numbers 1-9.")
                    return None
        grid.append(row)
    return grid

def fill_entries(grid):
    for i in range(9):
        for j in range(9):
            entries[i][j].delete(0, tk.END)
            entries[i][j].insert(0, str(grid[i][j]))

def solve_button_click():
    grid = get_grid_from_entries()
    if grid is None:
        return
    if solve_sudoku(grid):
        fill_entries(grid)
        messagebox.showinfo("Sudoku Solver", "Puzzle solved successfully!")
    else:
        messagebox.showinfo("Sudoku Solver", "No solution exists for this puzzle.")

# Create main window
root = tk.Tk()
root.title("Sudoku Solver")
root.geometry("500x550")
root.resizable(False, False)

entries = []
for i in range(9):
    row_entries = []
    for j in range(9):
        e = tk.Entry(root, width=3, font=("Arial", 18), justify="center")
        e.grid(row=i, column=j, padx=5, pady=5)
        row_entries.append(e)
    entries.append(row_entries)

solve_btn = tk.Button(root, text="Solve Sudoku", command=solve_button_click, font=("Arial", 14), bg="lightblue")
solve_btn.grid(row=9, column=0, columnspan=9, pady=20)

root.mainloop()
