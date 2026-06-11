import mysql.connector
import tkinter as tk
from tkinter import *

my_connect = mysql.connector.connect(
    host="localhost",
    password="AnannyaMishra25@!",
    user="root",
    database="CO2DATA"
)

my_cursor= my_connect.cursor()

my_w=tk.Tk()
my_w.geometry("1100x950+10+40")
my_w.geometry()

#------------------------------- FOSSIL FUELS-------------------------------
l1=tk.Label(my_w,text='Enter the Country Name', font=['Arial',20])
l1.grid(row=1,column=0,padx=0,pady=20)

t1=tk.Entry(my_w,bg='yellow',font=['Arial',15],justify='center')
t1.grid(row=2,column=0,padx=10,pady=20)

b1=tk.Button(my_w,text='Show CO2 emissions (per capita) from Fossil Fuels',font=['Arial',15],bg='light green',command=lambda:Fossil_Fuels(t1.get()))
b1.grid(row=3,column=0,padx=50,pady=20)

my_str=tk.StringVar()
my_str.set('Output here -> ')

l2=tk.Label(my_w,textvariable=my_str,font=['Arial',15],fg='red')
l2.grid(row=4,column=0,padx=50,pady=20)
my_str.set("Output 1-->")

#------------------------------- LAND USE CHANGE-------------------------------
cb1=tk.Button(my_w,text='Show CO2 emissions (per capita) from Land Use Change',font=['Arial',15],bg='light green',command=lambda:Land_Use_Change(t1.get()))
cb1.grid(row=5,column=0,padx=50,pady=20)

cmy_str=tk.StringVar()
cmy_str.set('Output here 2-->')

cl2=tk.Label(my_w,textvariable=cmy_str,font=['Arial',15],fg='red')
cl2.grid(row=6,column=0,padx=50,pady=20)
cmy_str.set("Output 2-> ")

#------------------------------- COAL-------------------------------
ccb1=tk.Button(my_w,text='Show CO2 emissions (per capita) from Coal',font=['Arial',15],bg='light green',command=lambda:Coal(t1.get()))
ccb1.grid(row=7,column=0,padx=50,pady=20)

ccmy_str=tk.StringVar()
ccmy_str.set('Output here 3-->')

ccl2=tk.Label(my_w,textvariable=ccmy_str,font=['Arial',15],fg='red')
ccl2.grid(row=8,column=0,padx=50,pady=20)
ccmy_str.set("Output 3-> ")

#------------------------------- CEMENT-------------------------------
bccb1=tk.Button(my_w,text='Show CO2 emissions (per capita) from Cement',font=['Arial',15],bg='light green',command=lambda:Cement(t1.get()))
bccb1.grid(row=9,column=0,padx=50,pady=20)

bccmy_str=tk.StringVar()
bccmy_str.set('Output here 4-->')

bccl2=tk.Label(my_w,textvariable=bccmy_str,font=['Arial',15],fg='red')
bccl2.grid(row=10,column=0,padx=50,pady=20)
bccmy_str.set("Output 4-> ")

# Fossil Fuels
my_cursor.execute("SELECT Country_Name FROM CO2_FOSSIL_FUELS GROUP BY Country_Name ORDER BY SUM(CO2_Emissions_Per_Capita) DESC LIMIT 1")
country_nameFF = my_cursor.fetchone()[0]  # Get the country name directly
my_cursor.execute("SELECT SUM(CO2_Emissions_Per_Capita) FROM CO2_FOSSIL_FUELS WHERE Country_Name = %s", (country_nameFF,))
max_valueFF = my_cursor.fetchone()[0]  # Get the sum directly
label1 = tk.Label(my_w, text=f"Country with the maximum CO₂ emissions from Fossil Fuels: {country_nameFF} -> {max_valueFF}", font=("Arial", 12), fg='blue')
label1.grid(padx=10, pady=10)

# Land Use Change
my_cursor.execute("SELECT Country_Name FROM CO2_LAND_USE_CHANGE GROUP BY Country_Name ORDER BY SUM(CO2_Emissions_Per_Capita) DESC LIMIT 1")
country_nameLUC = my_cursor.fetchone()[0]
my_cursor.execute("SELECT SUM(CO2_Emissions_Per_Capita) FROM CO2_LAND_USE_CHANGE WHERE Country_Name = %s", (country_nameLUC,))
max_valueLUC = my_cursor.fetchone()[0]
label2 = tk.Label(my_w, text=f"Country with the maximum CO₂ emissions from Land Use Change: {country_nameLUC}-> {max_valueLUC}", font=("Arial", 12), fg='blue')
label2.grid(padx=10, pady=10)

# Coal
my_cursor.execute("SELECT Country_Name FROM CO2_COAL GROUP BY Country_Name ORDER BY SUM(CO2_Emissions_Per_Capita) DESC LIMIT 1")
country_nameCOAL = my_cursor.fetchone()[0]
my_cursor.execute("SELECT SUM(CO2_Emissions_Per_Capita) FROM CO2_COAL WHERE Country_Name = %s", (country_nameCOAL,))
max_valueCOAL = my_cursor.fetchone()[0]
label3 = tk.Label(my_w, text=f"Country with the maximum CO₂ emissions from Coal: {country_nameCOAL} -> {max_valueCOAL}", font=("Arial", 12), fg='blue')
label3.grid(padx=10, pady=10)

def Fossil_Fuels(id1):
    try:
        val=str(id1)
        my_data=(val,)
        try:
            query="SELECT SUM(CO2_Emissions_Per_Capita) FROM CO2_FOSSIL_FUELS where Country_Name=%s"
            my_cursor.execute(query,my_data)
            result=my_cursor.fetchall()
            my_str.set(result)
        except:
            my_str.set("Database not found")
    except:
        my_str.set("Check Input")

def Land_Use_Change(id2):
    try:
        cval=str(id2)
        cmy_data=(cval,)
        try:
            query="SELECT SUM(CO2_Emissions_Per_Capita) FROM CO2_LAND_USE_CHANGE where Country_Name=%s"
            my_cursor.execute(query,cmy_data)
            cresult=my_cursor.fetchall()
            cmy_str.set(cresult)
        except:
            cmy_str.set("Database not found")
    except:
        cmy_str.set("Check Input")

def Coal(id3):
    try:
        ccval=str(id3)
        ccmy_data=(ccval,)
        try:
            query="SELECT SUM(CO2_Emissions_Per_Capita) FROM CO2_COAL where Country_Name=%s"
            my_cursor.execute(query,ccmy_data)
            ccresult=my_cursor.fetchall()
            ccmy_str.set(ccresult)
        except:
            ccmy_str.set("Database not found")
    except:
        ccmy_str.set("Check Input")

def Cement(id4):
    try:
        val=str(id4)
        bccmy_data=(val,)
        try:
            query="SELECT SUM(CO2_Emissions_Per_Capita) FROM CO2_CEMENT where Country_Name=%s"
            my_cursor.execute(query,bccmy_data)
            cccresult=my_cursor.fetchall()
            bccmy_str.set(cccresult)
        except:
            bccmy_str.set("Database not found")
    except:
        bccmy_str.set("Check Input")

my_w.mainloop()
