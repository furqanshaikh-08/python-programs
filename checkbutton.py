import tkinter as tk
def show():
	if(var.get()==1):
		l.config(text="Checkbutton clicked")
	else:
		l.config(text="none")
window=tk.Tk()
var=tk.IntVar()
cb=tk.Checkbutton(window,text="check me",variable=var).pack(padx=10,pady=10)
btn=tk.Button(window,command=show).pack(padx=30,pady=30)
l=tk.Label(window,text="Check button Unclicked")
l.pack(padx=20,pady=20)
window.mainloop()