# import tkinter as tk

# class DrawingPad:
#     def __init__(self, root, canvas_size=28, pixel_size=10, bg="white"):
#         self.root = root
#         self.root.title("Simple Drawing Pad")

#         self.pixel_size = pixel_size
#         self.canvas_size = canvas_size

#         self.canvas = tk.Canvas(root, bg=bg, width=canvas_size * pixel_size, height=canvas_size * pixel_size)
#         self.canvas.pack(expand=tk.YES, fill=tk.BOTH)

#         self.canvas.bind("<B1-Motion>", self.paint)

#         self.create_pixel_matrix()
#         # self.end_button = tk.Button(root, text="Process", command=self.Process)
#         # self.end_button.pack(side=tk.BOTTOM)
#         self.clear_button = tk.Button(root, text="clear", command=self.clear)
#         self.clear_button.pack(side=tk.BOTTOM)

#     def create_pixel_matrix(self):
#         self.pixel_matrix = [[0] * self.canvas_size for _ in range(self.canvas_size)]
        

#     def paint(self, event):
#         x = event.x // self.pixel_size
#         y = event.y // self.pixel_size

#         if 0 <= x < self.canvas_size and 0 <= y < self.canvas_size and self.pixel_matrix[y][x] == 0:
#             x1, y1 = x * self.pixel_size, y * self.pixel_size
#             x2, y2 = x1 + self.pixel_size, y1 + self.pixel_size
#             self.canvas.create_rectangle(x1, y1, x2, y2, fill="black", outline="")
#             self.pixel_matrix[y][x] = 3
#     #         self.print_pixel_matrix()

#     # def print_pixel_matrix(self):
#     #     for row in self.pixel_matrix:
#     #         print(row)
#     def end_application(self):
#         self.root.destroy()
    
#     def clear(self):
#         self.canvas.delete("all")
#         self.create_pixel_matrix()

# if __name__ == "__main__":
#     root = tk.Tk()
#     drawing_pad = DrawingPad(root, canvas_size=28, pixel_size=10)
#     root.mainloop()


import tkinter as tk
import numpy as np

class DrawingPad:
    def __init__(self, root, width=560, height=560, bg="black"):
        self.root = root
        self.root.title("Simple Drawing Pad")

        self.canvas = tk.Canvas(root, bg=bg, width=width, height=height)
        self.canvas.pack(expand=tk.YES, fill=tk.BOTH)

        self.canvas.bind("<B1-Motion>", self.paint)

        self.pixel_size = 3  # Adjust the pixel size for larger or smaller pixels
        self.color = "black"

        self.create_pixel_matrix()

        self.done_button = tk.Button(root, text="Done", command=self.done)
        self.done_button.pack(side=tk.BOTTOM)
        self.process_button = tk.Button(root, text="Process", command=self.make_predictions)
        self.process_button.pack(side=tk.BOTTOM)
        self.clear_button = tk.Button(root, text="clear", command=self.clear)
        self.clear_button.pack(side=tk.BOTTOM)


    def create_pixel_matrix(self):
        self.pixel_matrix = [[0] * (self.canvas.winfo_reqwidth() // self.pixel_size) for _ in range(self.canvas.winfo_reqheight() // self.pixel_size)]

    def paint(self, event):
        x = event.x // self.pixel_size
        y = event.y // self.pixel_size

        if self.pixel_matrix[y][x] == 0:
            x1, y1 = x * self.pixel_size, y * self.pixel_size
            x2, y2 = x1 + self.pixel_size, y1 + self.pixel_size
            self.canvas.create_rectangle(x1, y1, x2, y2, fill="white", outline="")
            self.pixel_matrix[y][x] = 255
    
    def done(self):
        self.pixel_matrix=np.array(self.pixel_matrix)
        print(self.pixel_matrix)
        resized_matrix = np.zeros((28, 28), dtype=float)

        for i in range(28):
            for j in range(28):
                block = self.pixel_matrix[i * 20:(i + 1) * 20, j * 20:(j + 1) * 20]
                if np.count_nonzero(block) > 0:
                    resized_matrix[i, j] = np.mean(block)
        print("Resized Matrix:")
        print(resized_matrix)
    
    def end_application(self):
        self.root.destroy()
    
    def clear(self):
        self.canvas.delete("all")
        self.create_pixel_matrix()
    
    def make_predictions(self):
        X=[]
        print(self.pixel_matrix)
        for x in range(28):
            for y in range(28):
                X.append([self.pixel_matrix[x][y]])
        X = np.array(X)
        print(X)
        resized_matrix = np.zeros((28, 28), dtype=float)

        for i in range(28):
            for j in range(28):
                block = X[i * 20:(i + 1) * 20, j * 20:(j + 1) * 20]
                if np.count_nonzero(block) > 0:
                    resized_matrix[i, j] = np.mean(block)
        print("Resized Matrix:")
        print(resized_matrix)
        resized_matrix=resized_matrix/255.
        # _, _, _, A2 = forward_prop(loaded_W1,loaded_b1,loaded_W2,loaded_b2, X)
        # predictions = get_predictions(A2)
        # print("Prediction : ", predictions)


if __name__ == "__main__":
    root = tk.Tk()
    drawing_pad = DrawingPad(root)
    root.mainloop()