import tkinter as tk
from tkinter import filedialog , messagebox


#Main Window code 
root = tk.Tk()
root.title("Notepad")
root.geometry("800x600")


#create text Area
text = tk.Text(
    root, 
    wrap=tk.WORD, 
    font=("Arial", 12)
)
text.pack(
    fill=tk.BOTH,
    expand=True
)

#logic code 

#  Fuction 1 "create a new file"
def new_file():
    text.delete(1.0,tk.END)

# Fuction 2 "open a file"
def open_file():
# open file dielog box
    file_path = filedialog.askopenfilename( 
        defaultextension=".txt",
        filetypes=[("Text Files", "*.txt")] #it is only allow a 'TXT" file to open
    )

    if file_path:
        #open file 
        with open(file_path , "r") as file:
            text.delete(1.0, tk.END)
            text.insert(tk.END , file.read())

# Function 3 "save a file"
def save_file():
    #save file dielog box
    file_path = filedialog.asksaveasfilename(
        defaultextension=".txt",
        filetypes=[("Text Files", "*.txt")]
    )
    if file_path:
        with open(file_path , "w") as file:
            file.write(text.get(1.0, tk.END))

    messagebox.showinfo("file saved successfully")

# Manu

manu=tk.Menu(root)
root.config(menu=manu)

file_manu=tk.Menu(manu)
manu.add_cascade(label="File" , menu=file_manu)
# new , open , save , exit
file_manu.add_command(label="New" , command=new_file)
file_manu.add_command (label="Open" , command=open_file)
file_manu.add_command(label="Save" , command=save_file)
file_manu.add_separator()
file_manu.add_command(label="Exit" , command=root.quit)



root.mainloop()