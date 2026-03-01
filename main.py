import tkinter as tk
from arayuz import CipherApp

if __name__ == "__main__":
    pencere = tk.Tk()
    uygulama = CipherApp(pencere)
    pencere.mainloop()