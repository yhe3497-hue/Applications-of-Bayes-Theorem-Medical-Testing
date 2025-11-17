import numpy as np
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.figure import Figure
import tkinter as tk
from tkinter import messagebox as msgbox
from tkinter import ttk
import sqlite3 as s
import csv
from sklearn.linear_model import LinearRegression
from sklearn.feature_selection import f_regression
from sklearn import metrics
from tkinter import font, PhotoImage
import random
def sl():
    global a,b,c,d
    w_1=tk.Toplevel()                                                      
    w_1.title('資料輸入')
    w_1.geometry("410x370")
    #w_1.config(bg='#FF8800')ax+by+c=0
    a=tk.IntVar()
    b=tk.IntVar() 
    c=tk.IntVar() 
    d=tk.IntVar()
    max_x=tk.IntVar() 
    tk.Label(w_1, text='k個成年人:',font='40').place(x=30,y=30)    
    tk.Entry(w_1, width=10, textvariable=a).place(x=190,y=30)
    tk.Label(w_1, text='n人會得到:',font='12').place(x=30,y=65)
    tk.Entry(w_1, width=10, textvariable=b).place(x=190,y=60)
    tk.Label(w_1, text='患有該疾病的人測出結果為陽性:',font='12').place(x=30,y=95)
    tk.Entry(w_1, width=10, textvariable=c).place(x=320,y=90)
    tk.Label(w_1, text='非病人測出結果為陽性(緯陽性):',font='12').place(x=30,y=135)
    tk.Entry(w_1, width=10, textvariable=d).place(x=320,y=135)
    tk.Button(w_1,text ='確定', command=cheak).place(x=200,y=180)
    w_1.mainloop()
def cheak():
    global ansyy,ansyn,ansnn,ansny,TN,FP,FN,TP
    k= a.get()
    n= b.get() 
    g = c.get()   
    m = d.get() 
    ansyy = ((n/k)*(g/100)) / (((n/k)*(g/100)) + ((k-n)/k)*(m/100))
    ansyn = ((k-n)/k*(m/100)) / (((n/k)*(g/100)) + ((k-n)/k)*(m/100))
    ansnn = ((k-n)/k*(1-(m/100))) / (((n/k)*(1-(g/100))) + ((k-n)/k)*(1-(m/100)))
    ansny = (n/k*(1-(g/100))) / (((n/k)*(1-(g/100))) + ((k-n)/k)*(1-(m/100)))
    TP = n * g/100      # 患病且檢測陽性的人
    FP = (k - n) * m/100 # 非病人但檢測陽性的人
    FN = n * (1 - g/100) # 患病但檢測陰性的人
    TN = (k - n) * (1 - m/100) # 非病人且檢測陰性的人
    msgbox.showinfo("結果", 
f"陽性反應，的確罹患該疾病的機率為{ansyy:.2f}，約 {TP:.2f} 人\n"
f"陽性反應，無罹患該疾病的機率為{ansyn:.2f}，約 {FP:.2f} 人\n"
f"陰性反應，無患該疾病的機率為 {ansnn:.2f}，約 {TN:.2f} 人\n"
f"陰性反應，的確罹患該疾病的機率為{ansny:.2f}，約 {FN:.2f} 人")
def one_view():
    w_3= tk.Tk()
    w_3.title("長條圖視覺化")
    w_3.geometry("400x400")
    labels = ["有病&陽性", "沒病&陽性" ,"沒病&陰性","有病&陰性"]
    values = [TP,FP,TN,FN]
    colors = ['red', 'blue', 'green', 'orange']


    # 建立 Matplotlib 圖形
    fig, ax = plt.subplots(figsize=(5, 4))
    bars = ax.bar(labels, values, color=colors)
    
    # 在長條上方加數值標籤
    for bar in bars:
        height = bar.get_height()
        ax.text(bar.get_x() + bar.get_width()/2, height + 1.5, str(height),
                ha='center', va='bottom')
    
    ax.set_ylabel("人數")
    ax.set_title("檢測結果長條圖")
    # 將圖形嵌入 tkinter
    canvas = FigureCanvasTkAgg(fig, master=w_3)
    canvas.draw()
    canvas.get_tk_widget().pack(fill=tk.BOTH, expand=1)
    plt.rcParams['font.family'] = 'Microsoft JhengHei'
    plt.rcParams['axes.unicode_minus'] = False
    w_3.mainloop()


          
def two_view():
    w_2= tk.Tk()
    w_2.title("圓餅圖")
    w_2.geometry("400x400")
    # 類別（X 軸）有病 & 陽性 (真陽性)有病 & 陰性 (假陰性)沒病 & 陽性 (假陽性)沒病 & 陰性 (真陰性)
   # 四個類別
    labels = ["有病&陽性", "有病&陰性","沒病&陰性","沒病&陽性"]
    values = [ansyy,ansyn,ansnn,ansny]
    colors = ["skyblue", "orange", "red", "green"]
    plt.rcParams['font.family'] = 'Microsoft JhengHei'
    plt.rcParams['axes.unicode_minus'] = False
    fig, ax = plt.subplots(figsize=(4, 4))  # 可以控制大小
    ax.pie(values, labels=labels, colors=colors, autopct='%1.1f%%', startangle=90)
    ax.axis('equal')  # 讓圓形不是橢圓
    canvas = FigureCanvasTkAgg(fig, master=w_2)
    canvas.draw()
    canvas.get_tk_widget().pack(fill=tk.BOTH, expand=1)
    w_2.mainloop()


          
win = tk.Tk()
win.title(' 貝氏定理應用 – 醫學檢測')
win.geometry('400x300')#寬*高
#win.config(bg='#F0BBFF')#可以換顏色
menu = tk.Menu(win)#產生第一層功能表    
win.config(menu=menu)#綁定功能表

maintain_menu = tk.Menu(menu,tearoff = False)
menu.add_cascade(label="資料輸入",menu=maintain_menu)
maintain_menu.add_command(label="設定",command=sl)

view_menu = tk.Menu(menu,tearoff = False)
menu.add_cascade(label="視覺化結果",menu=view_menu)
view_menu.add_command(label="長條圖",command=one_view)
view_menu.add_command(label="圓餅圖",command=two_view)

win.mainloop()
