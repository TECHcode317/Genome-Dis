import tkinter as tk
from tkinter import *
from tkinter import messagebox
from subprocess import Popen
from tkinter.filedialog import askopenfilename
import sys
import os

root = tk.Tk()
root.title("NUCLEAR NORM LOG LIKELIHOOD CONTINUOUS TIME AUTOREGRESSIVE RECURRENT NEURAL BASED GENOME DISORDER PREDICTION")
root.geometry('1350x768+0+0')

tk.Label(root, 
		 text="NUCLEAR NORM LOG LIKELIHOOD CONTINUOUS TIME AUTOREGRESSIVE RECURRENT NEURAL BASED",
		 fg = "black",
		 font = "Helvetica 16 bold italic").pack(pady=30,padx=0)
		 
tk.Label(root, 
		 text="GENOME DISORDER PREDICTION",
		 fg = "black",
		 font = "Helvetica 16 bold italic").pack(pady=1,padx=0)


		 
def b1():
    
        os.system('python GC.py')

def b2():
	os.system('python NuclearNormMinimizationbasedPreprocessing.py')
                
def b3():

        os.system('python FE.py')
               
def b4():
       os.system('python DP.py')
       
               	
def b5():
    
    os.system('python PRF.py')

def b6():
    
    os.system('python CS.py')



    
		 
b1=Button(root,text="Genome Data Collection",command=b1,fg="yellow",bg="black",font = "Helvetica 13 bold italic")
b1.place(x=500,y=200)
b1.configure(width=35,height=1)

b2=Button(root,text="PreProcessing",command=b2,fg="yellow",bg="black",font = "Helvetica 13 bold italic")
b2.place(x=500,y=250)
b2.configure(width=35,height=1)

b3=Button(root,text="Gradient Feature Engineering",command=b3,fg="yellow",bg="black",font = "Helvetica 13 bold italic")
b3.place(x=500,y=300)
b3.configure(width=35,height=1)

b4=Button(root,text="Genome Disorder prediction",command=b4,fg="yellow",bg="black",font = "Helvetica 13 bold italic")
b4.place(x=500,y=350)
b4.configure(width=35,height=1)



l2=tk.Label(root,text="Performance",fg = "black",font = "Helvetica 16 bold italic")
l2.place(x=600,y=430)

b5=Button(root,text="Genome Dataset with and without preprocessing",command=b5,fg="yellow",bg="black",font = "Helvetica 13 bold italic")
b5.place(x=440,y=480)
b5.configure(width=45,height=1)

b6=Button(root,text="Convergence speed (ms)",command=b6,fg="yellow",bg="black",font = "Helvetica 13 bold italic")
b6.place(x=500,y=530)
b6.configure(width=35,height=1)



root.mainloop()
