import tkinter as tk
from numpy import *
class App(tk.Tk):
    def __init__(self):
        tk.Tk.__init__(self)
        # ... other initialization
        
        self.canvas = tk.Canvas(self, width=300, height=300, bg="white", cursor="cross")
        self.label = tk.Label(self, text="Thinking..", font=("Helvetica", 48))
        self.classify_btn = tk.Button(self, text="Recognize", command=self.classify_handwriting)
        self.button_clear = tk.Button(self, text="Clear", command=self.clear_all)
        # ... placing widgets on the grid
        
    # def classify_handwriting(self):
    #     HWND = self.canvas.winfo_id()
    #     rect = win32gui.GetWindowRect(HWND)
    #     im = ImageGrab.grab(rect)
    #     digit, acc = predict_digit(im)
    #     self.label.configure(text=str(digit) + ', ' + str(int(acc * 100)) + '%')

def predict_digit(img):
    img = img.resize((28, 28))
    img = img.convert('L')
    img = np.array(img)
    img = img.reshape(1, 28, 28, 1)
    img = img / 255.0
    res = model.predict([img])[0]
    return np.argmax(res), max(res)