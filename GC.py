import tkinter as tk
from tkinter import *
from tkinter import messagebox
from subprocess import Popen
from tkinter.filedialog import askopenfilename
import sys
import numpy as np
import os
from tkinter import filedialog
import random

Input = open("File", "w")

root = tk.Tk()
root.withdraw()
file_path = filedialog.askopenfilename()

Input.write(file_path)
Input.close()

k=0
IRD=open(file_path,"r")
Data=open("Input.csv","w")
for line in IRD:

    if(k<70001):
        
        Data.write(str(line))
    k=k+1
Data.close();


root=tk.Tk()
root.title("Genomes Data Collection")
root.geometry('1366x768+0+0')


tk.Label(root,
            text="Genomes Data Collection",
            fg='black',
            font="Helvatica 16 bold italic").pack(pady=65,padx=10)

scrollbar = Scrollbar(root)
scrollbar.pack( side = RIGHT, fill = Y )
mylist = Listbox(root, yscrollcommand = scrollbar.set )
mylist.place(x=1200,y=100)
mylist.pack(padx=200)
mylist.config(fg='white', bg='black', width=150,height=10)

Idata=open("Input.csv",'r')

for line in Idata:

       
    mylist.insert(END, str(line))
        
    
mylist.pack( side=LEFT, fill= BOTH) 
scrollbar.config( command = mylist.yview )



messagebox.showinfo('Message Info','Genomes Data Collected Successfully')

root.mainloop()

