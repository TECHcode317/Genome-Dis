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
import random


root = tk.Tk()
root.title("Genome Disorder Prediction")
root.geometry('1366x768+0+0')


tk.Label(root,
             text="Genome Disorder Prediction",
             fg = "black",
             font = "Gabriola 22 bold").pack(pady=50,padx=0)



os.system('python DisorderPrediction.py')

messagebox.showinfo('Message Info','Success')

scrollbar = Scrollbar(root)
scrollbar.pack( side= RIGHT, fill = Y )
mylist = Listbox(root, yscrollcommand = scrollbar.set ,fg="white",bg="black")
mylist.place(x=50,y=10)
mylist.pack(padx=100,pady=5)
mylist.config(width=300,height=1)


file5 = open("RD.csv","r")
bw = open("GeneticDisorder.csv","w")
for line4 in file5:

   if 'Single-gene inheritance diseases' in line4:
              
      
      mylist.insert(END, str(line4)+"----->"+"Single-gene inheritance diseases"+"\n")
      mylist.pack(side = LEFT, fill = BOTH )

      bw.write(str(line4)+"----->"+"Single-gene inheritance diseases"+"\n")
      
                       
   elif 'Mitochondrial' in line4:

      
      mylist.insert(END, str(line4)+"----->"+"Mitochondrial genetic inheritance disorders"+"\n")
      mylist.pack( side = LEFT, fill = BOTH )
      bw.write(str(line4)+"----->"+"Mitochondrial genetic inheritance disorders"+"\n")
      
                       
   else:

      
      mylist.insert(END, str(line4)+"----->"+"Multifactorial genetic inheritance disorders"+"\n")
      mylist.pack( side = LEFT, fill = BOTH )
      bw.write(str(line4)+"----->"+"Multifactorial genetic inheritance disorders"+"\n")

scrollbar.config( command = mylist.yview )

bw.close();


root.mainloop()
                
                
