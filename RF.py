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
root.title("Genome Relevant Feature Extraction")
root.geometry('1366x768+0+0')


tk.Label(root,
             text="Genome Relevant Feature Extraction",
             fg = "black",
             font = "Gabriola 22 bold").pack(pady=50,padx=0)


def b1():

   os.system('python RD.py')
   
    

scrollbar = Scrollbar(root)
scrollbar.pack( side= RIGHT, fill = Y )
mylist = Listbox(root, yscrollcommand = scrollbar.set ,fg="white",bg="black")
mylist.place(x=50,y=10)
mylist.pack(padx=450,pady=5)
mylist.config(width=70,height=1)

file5 = open("RF","r")
for line4 in file5:
    data5 = line4.split(",");

    mylist.insert(END, str(line4).center(30))
    mylist.pack( side = LEFT, fill = BOTH )
scrollbar.config( command = mylist.yview )

b1=Button(root, text="Apply", command=b1,fg="black",font= "Helvatica 13 bold italic")
b1.place(x=1000,y=200)
b1.configure(width=15,height=1)

root.mainloop()
                
                
