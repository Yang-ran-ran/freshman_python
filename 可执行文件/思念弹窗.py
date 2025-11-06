import tkinter as tk
import random
import threading
import time
from pyexpat.errors import messages
messages=[
     "想你啦!","注意休息哦","发来啦一条想念","晚安好梦哦，小双","今天也要记得吃饭呢!"
     ,"摸摸头~","睡不着,听我讲故事吧~","天天开心哦","我想你啦","和我一起吃早餐呗"
     ,"今天也要加油呢!","爱你哦，小双!","想你~","天冷，别感冒呢!","见面嘛,想你啦!"
     ,"抱一抱呗","在吗?","要记得喝热水呢!","好想在你身边啊!","喝杯奶茶呗","期待我们的下次见面呢!"
     ,"想你想的睡不着呢","希望你也想我啊","你让我的世界更加美好呢","你是我的一束光哦!"
     ,"早点睡哦!","每一天都在想你呢!","别熬夜呢","不要一直刷手机哦~","永远爱你呢，小双!"
]
colors=['lightpink','lightblue','lightgreen','lavender','lightcyan','plum','bisque']
def dow():
    window=tk.Tk()
    width=window.winfo_screenwidth()
    height=window.winfo_screenheight()
    x=random.randrange(0,width)
    y=random.randrange(0,height)
    win_width=random.randint(100,200)
    win_height=random.randint(50,100)
    window.title("爱你小双")
    window.geometry("220x50"+"+"+str(x)+"+"+str(y))
    msg=random.choice(messages)
    tk.Label(window,
             text=msg,
             bg=random.choice(colors),
             font=("黑体",10),
             width=win_width,
             height=win_height
             ).pack()
    window.mainloop()
threads=[]
for i in range(200):
    t=threading.Thread(target=dow)
    threads.append(t)
    time.sleep(0.05)
    threads[i].start()