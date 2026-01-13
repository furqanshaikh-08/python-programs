import tkinter as tk
def display():
	l.config(text="button clicked!!!")
window=tk.Tk()
btn=tk.Button(window,text="Click me!!",command=display).pack(padx=20,pady=20)
l=tk.Label(window,text="click here")
l.pack(padx=30,pady=30)
window.mainloop()