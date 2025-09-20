# -*- coding: utf-8 -*-

import tkinter as tk
from tkinter import *
from tkinter import messagebox
from subprocess import Popen
from tkinter import filedialog
from tkinter.filedialog import askopenfilename
import sys
import os
import csv

root = tk.Tk()
root.title("Feature Extraction")
root.geometry('1366x768+0+0')


tk.Label(root,
             text="Feature Extraction",
             fg = "black",
             font = "Gabriola 22 bold").pack(pady=50,padx=0)


def cb1():
   os.system('python RF.py')

   messagebox.showinfo('Message Info','Success')

  

scrollbar = Scrollbar(root)
scrollbar.pack( side= RIGHT, fill = Y )
mylist = Listbox(root, yscrollcommand = scrollbar.set ,fg="white",bg="black")
mylist.place(x=50,y=10)
mylist.pack(padx=300,pady=5)
mylist.config(width=100,height=1)

file5 = open("Features","r")
for line4 in file5:
    
    mylist.insert(END, str(line4).center(30))
    mylist.pack( side = LEFT, fill = BOTH )
scrollbar.config( command = mylist.yview )

cb1=Checkbutton(root, text="Relevant Features", command=cb1,fg="black",font= "Helvatica 13 bold italic")
cb1.place(x=1120,y=300)
cb1.configure(width=15,height=1)

root.mainloop()
                
                
