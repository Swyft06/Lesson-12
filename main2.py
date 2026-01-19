from tkinter import *
import os
from gtts import gTTS
root = Tk()
root.title("Message audio")
root.geometry("300x100")

def playsound():
    audio = gTTS(text="bonjour",lang="fr",slow = False)
    audio.save("greet.wav")
    os.system("greet.wav")

title = Label(root,text= "Click the button to hear a greeting")
title.place(x=50,y=30)

btn = Button(root,text = "Say Good Morning",command = playsound)
btn.place(x=100,y=60)


root.mainloop()
