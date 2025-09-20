import pandas as pd, numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler

import pandas as pd
import tkinter as tk
from tkinter import *
from tkinter import messagebox
from subprocess import Popen
from tkinter import filedialog
from tkinter.filedialog import askopenfilename
import sys
import os
import csv
import openpyxl

root = tk.Tk()
root.title("Feature Extraction")
root.geometry('1366x768+0+0')


tk.Label(root,
             text="Feature Extraction",
             fg = "black",
             font = "Gabriola 22 bold").pack(pady=50,padx=0)



scrollbar = Scrollbar(root)
scrollbar.pack( side= RIGHT, fill = Y )
mylist = Listbox(root, yscrollcommand = scrollbar.set ,fg="white",bg="black")
mylist.place(x=50,y=10)
mylist.pack(padx=250,pady=5)
mylist.config(width=150,height=1)



file = open('PP.csv','r')
Data2=open("RD.csv",'w')
for line in file:
    data5 = line.split(",");

    if 'PID' in line:
        

        mylist.insert(END, str(line))
        mylist.pack( side = LEFT, fill = BOTH )            
        Data2.write(str(line))
            
Data2.close();
scrollbar.config( command = mylist.yview )
messagebox.showinfo('Message Info','Success')


root.mainloop()

