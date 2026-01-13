import tkinter as tk
def show():
	ct=e.get()
	l.config(text=ct)
window=tk.Tk()
e=tk.Entry(window,fg="grey")
e.pack(padx=10,pady=10)
bt=tk.Button(window,text="Enter",command=show).pack(padx=20,pady=20)
l=tk.Label(window,text="")
l.pack(padx=30,pady=30)
window.mainloop()