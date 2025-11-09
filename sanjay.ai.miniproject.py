import tkinter as tk
from tkinter import messagebox

# ---------- Sudoku Solver (Backtracking) ----------
def find_empty(board):
    for i in range(9):
        for j in range(9):
            if board[i][j] == 0:
                return i, j
    return None

def valid(board, num, pos):
    row, col = pos
    # Row check
    if num in board[row]:
        return False
    # Column check
    for i in range(9):
        if board[i][col] == num:
            return False
    # 3x3 box check
    box_x, box_y = col // 3, row // 3
    for i in range(box_y * 3, box_y * 3 + 3):
        for j in range(box_x * 3, box_x * 3 + 3):
            if board[i][j] == num:
                return False
    return True

def solve(board):
    find = find_empty(board)
    if not find:
        return True
    row, col = find
    for num in range(1, 10):
        if valid(board, num, (row, col)):
            board[row][col] = num
            if solve(board):
                return True
            board[row][col] = 0
    return False

# ---------- GUI ----------
class SudokuGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Sudoku Game (AI Mini Project)")
        self.entries = [[None for _ in range(9)] for _ in range(9)]
        self.board = [[0 for _ in range(9)] for _ in range(9)]
        self.create_grid()
        self.create_buttons()

    def create_grid(self):
        for i in range(9):
            for j in range(9):
                e = tk.Entry(self.root, width=3, font=('Arial', 18), justify='center',
                             highlightthickness=1, highlightcolor='black')
                e.grid(row=i, column=j, padx=2, pady=2)
                self.entries[i][j] = e
        # Bold grid lines
        for i in range(9):
            for j in range(9):
                if i % 3 == 0:
                    self.entries[i][j].grid_configure(pady=(4, 2))
                if j % 3 == 0:
                    self.entries[i][j].grid_configure(padx=(4, 2))

    def create_buttons(self):
        tk.Button(self.root, text="Solve", command=self.solve_puzzle,
                  bg="#4CAF50", fg="white", width=10).grid(row=9, column=0, columnspan=3, pady=10)
        tk.Button(self.root, text="Check", command=self.check_board,
                  bg="#2196F3", fg="white", width=10).grid(row=9, column=3, columnspan=3)
        tk.Button(self.root, text="Reset", command=self.reset_board,
                  bg="#f44336", fg="white", width=10).grid(row=9, column=6, columnspan=3)

    def get_board(self):
        for i in range(9):
            for j in range(9):
                val = self.entries[i][j].get()
                self.board[i][j] = int(val) if val.isdigit() else 0

    def display_board(self):
        for i in range(9):
            for j in range(9):
                if self.board[i][j] != 0:
                    self.entries[i][j].delete(0, tk.END)
                    self.entries[i][j].insert(0, str(self.board[i][j]))

    def solve_puzzle(self):
        self.get_board()
        if solve(self.board):
            self.display_board()
            messagebox.showinfo("Success", "Puzzle Solved Successfully!")
        else:
            messagebox.showwarning("No Solution", "This Sudoku cannot be solved!")

    def check_board(self):
        self.get_board()
        for i in range(9):
            for j in range(9):
                num = self.board[i][j]
                if num != 0:
                    self.board[i][j] = 0
                    if not valid(self.board, num, (i, j)):
                        messagebox.showerror("Invalid", f"Conflict found at row {i+1}, col {j+1}")
                        self.board[i][j] = num
                        return
                    self.board[i][j] = num
        messagebox.showinfo("Valid", "No conflicts! Current board is valid so far.")

    def reset_board(self):
        for i in range(9):
            for j in range(9):
                self.entries[i][j].delete(0, tk.END)

# ---------- Main ----------
if __name__ == "__main__":
    root = tk.Tk()
    app = SudokuGUI(root)
    root.mainloop()
