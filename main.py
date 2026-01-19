from tkinter import *
import os
from gtts import gTTS
root = Tk()
root.title("Text to speech converter")
root.geometry("800x600")


def converter():
    language = "en"
    myobj = gTTS(text = entry.get(),lang=language,slow=False)
    myobj.save("convert.wav")
    os.system("convert.wav")


frame = Frame(root,height = "200",bg = "light green")
frame.pack(fill = X)
title = Label(frame,text="Text to Speech",font = ("bold",18),bg = "light green")
title.place(x=300,y=100)

frame2 = Frame(root,height = "400",bg = "light blue")
frame2.pack(fill = X)
entry = Entry(frame2,width = 50)
entry.place(x=250,y=100)

submit_btn = Button(frame2,text = "SUBMIT",width = 15,height = 2,command = converter)
submit_btn.place(x=350,y=200)







root.mainloop()
