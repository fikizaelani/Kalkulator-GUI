import tkinter as tk

def klik_tombol(value):
    current = entry.get()
    entry.delete(0, tk.END)
    entry.insert(0, current+value)

def hapus():
    entry.delete(0, tk.END)

def hitung():
    try:
        result = eval(entry.get())
        entry.delete(0, tk.END)
        entry.insert(0, str(result))
    except:
        entry.delete(0, tk.END)
        entry.insert(0, "eror")

root = tk.Tk()
root.title("Kalkulator Sederhana")

entry = tk.Entry(root, width=20, font=('Arial',16))
entry.grid(row=0, column=0, columnspan=4, padx=5, pady=5)

tombol_list = [
    ('7', 1, 0), ('8', 1, 1), ('9', 1, 2), ('/', 1, 3),
    ('4', 2, 0), ('5', 2, 1), ('6', 2, 2), ('*', 2, 3),
    ('1', 3, 0), ('2', 3, 1), ('3', 3, 2), ('-', 3, 3),
    ('0', 4, 0), ('.', 4, 1), ('+', 4, 2), ('=', 4, 3),
]

for (text, row, col) in tombol_list:
    if text == '=':
        tk.Button(root, text=text, width=5, height=2, command=hitung).grid(row=row, column=col)
    else:
        tk.Button(root, text=text, width=5, height=2, command=lambda t=text: klik_tombol(t)).grid(row=row, column=col)

tk.Button(root, text='C', width=5, height=2, command=hapus).grid(row=5, column=0, columnspan=4, sticky='we')

root.mainloop()
