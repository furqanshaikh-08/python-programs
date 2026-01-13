import tkinter as tk
def display():
	var=lb.curselection()
	l.config(text=var)

window=tk.Tk()
lb=tk.Listbox(window,height=10,selectmode=tk.SINGLE)
lb.pack(padx=10,pady=10)
l=tk.Label(window,text="Select something")
l.pack(padx=5,pady=5)
btn=tk.Button(window,command=display,text="submit").pack(padx=20,pady=20)
lis=['paris','london','america']
for i in lis:
	lb.insert(tk.END,i)

window.mainloop()