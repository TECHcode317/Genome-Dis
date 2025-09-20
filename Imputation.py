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
root.title("Imputation")
root.geometry('1366x768+0+0')


tk.Label(root,
             text="Imputation",
             fg = "black",
             font = "Gabriola 22 bold").pack(pady=50,padx=0)


scrollbar = Scrollbar(root)
scrollbar.pack( side= RIGHT, fill = Y )
mylist = Listbox(root, yscrollcommand = scrollbar.set ,fg="white",bg="black")
mylist.place(x=50,y=10)
mylist.pack(padx=150,pady=5)
mylist.config(width=160,height=1)

Data=open("PP.csv","w")
file5 = open("Input.csv","r")
for line4 in file5:
   data5 = line4.split(",");

   if not ',,,' in line4:
      
      mylist.insert(END, str(line4).center(30))
      Data.write(str(line4))
      mylist.pack( side = LEFT, fill = BOTH )
      
Data.close();
scrollbar.config( command = mylist.yview )
messagebox.showinfo('Message Info','Data Preprocessing process completed')

root.mainloop()
                
                
