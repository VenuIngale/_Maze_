import tkinter as tk
import random

CELL_SIZE = 30
ROWS, COLS = 15, 15 

class MazeGame:
    def __init__(self, root):
        self.root = root
        self.root.title("Minimalist Maze Generator 🧩")

        self.canvas = tk.Canvas(root, width=COLS * CELL_SIZE, height=ROWS * CELL_SIZE, bg='white')
        self.canvas.pack()

        self.maze = [[1 for _ in range(COLS)] for _ in range(ROWS)] 
        self.visited = [[False for _ in range(COLS)] for _ in range(ROWS)]
        self.generate_maze(0, 0)

        self.player_pos = (0, 0)
        self.goal_pos = (ROWS - 1, COLS - 1)

        self.draw_maze()
        self.draw_player()

        self.root.bind("<KeyPress>", self.move_player)

    def generate_maze(self, r, c):
        self.maze[r][c] = 0
        self.visited[r][c] = True

        directions = [(0, -2), (0, 2), (-2, 0), (2, 0)]
        random.shuffle(directions)

        for dr, dc in directions:
            nr, nc = r + dr, c + dc
            if 0 <= nr < ROWS and 0 <= nc < COLS and not self.visited[nr][nc]:
                wall_r, wall_c = r + dr // 2, c + dc // 2
                self.maze[wall_r][wall_c] = 0
                self.generate_maze(nr, nc)

    def draw_maze(self):
        for r in range(ROWS):
            for c in range(COLS):
                x1 = c * CELL_SIZE
                y1 = r * CELL_SIZE
                x2 = x1 + CELL_SIZE
                y2 = y1 + CELL_SIZE

                color = "#444" if self.maze[r][c] == 1 else "#eee"
                self.canvas.create_rectangle(x1, y1, x2, y2, fill=color, outline="white")

        gr, gc = self.goal_pos
        self.canvas.create_rectangle(gc * CELL_SIZE, gr * CELL_SIZE,
                                     (gc + 1) * CELL_SIZE, (gr + 1) * CELL_SIZE,
                                     fill="#aaffaa", outline="white")

    def draw_player(self):
        r, c = self.player_pos
        x1 = c * CELL_SIZE + 5
        y1 = r * CELL_SIZE + 5
        x2 = x1 + CELL_SIZE - 10
        y2 = y1 + CELL_SIZE - 10
        self.player = self.canvas.create_oval(x1, y1, x2, y2, fill="orange")

    def move_player(self, event):
        dir_map = {
            "Up": (-1, 0),
            "Down": (1, 0),
            "Left": (0, -1),
            "Right": (0, 1)
        }

        if event.keysym in dir_map:
            dr, dc = dir_map[event.keysym]
            new_r = self.player_pos[0] + dr
            new_c = self.player_pos[1] + dc

            if 0 <= new_r < ROWS and 0 <= new_c < COLS and self.maze[new_r][new_c] == 0:
                self.player_pos = (new_r, new_c)
                self.canvas.delete(self.player)
                self.draw_player()

                if self.player_pos == self.goal_pos:
                    self.canvas.create_text(COLS * CELL_SIZE // 2, ROWS * CELL_SIZE // 2,
                                            text="🎉 You Escaped!", font=("Arial", 24), fill="green")

if __name__ == "__main__":
    root = tk.Tk()
    MazeGame(root)
    root.mainloop()