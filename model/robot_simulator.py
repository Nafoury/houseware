import tkinter as tk
import time

class GridSim:
    def __init__(self, grid, path):
        self.grid = grid
        self.path = path
        self.rows = len(grid)
        self.cols = len(grid[0])
        self.cell_size = 50

        self.window = tk.Tk()
        self.canvas = tk.Canvas(self.window, width=self.cols*self.cell_size, height=self.rows*self.cell_size)
        self.canvas.pack()
        self.draw_grid()
        self.animate_path()

        self.window.mainloop()

    def draw_grid(self):
        for i in range(self.rows):
            for j in range(self.cols):
                color = "white"
                if self.grid[i][j] == 1:
                    color = "black"
                elif self.grid[i][j] == 2:
                    color = "red"
                self.canvas.create_rectangle(j*self.cell_size, i*self.cell_size,
                                             (j+1)*self.cell_size, (i+1)*self.cell_size,
                                             fill=color, outline="gray")

    def animate_path(self):
        for (i, j) in self.path:
            self.canvas.create_rectangle(j*self.cell_size, i*self.cell_size,
                                         (j+1)*self.cell_size, (i+1)*self.cell_size,
                                         fill="blue")
            self.window.update()
            time.sleep(0.3)
