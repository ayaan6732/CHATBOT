import Backend
from Backend import getresponse, getbotname
from datetime import datetime
import tkinter as tk
from tkinter import ttk,scrolledtext
def filesave(event,send=None,message=None):
  try:
    filename=f"chat_{datetime.now().strftime("%Y_%m_%d")}.txt"
    with open(filename,"a") as file:
      timestamp=datetime.now().strftime("%H:%M:%S")
      if event=="start":
       file.write(f"\n New chat started{datetime.now().strftime("%H:%M:%S")}")
      elif event=="end":
        file.write(f"\n Chat ended{datetime.now().strftime("%H:%M:%S")}")
      elif event=="message" and send and message:
        if send=="You":
          file.write(f"[{timestamp}]User: {message}")
        else:
          file.write(f"[{timestamp}]{send}: {message}")
  except Exception as e:
    print(f"Error save in chat {e}")
def sendmessage():
  global entry
  usermessage=entry.get().strip()
  if usermessage:
    addmessage("You",usermessage)
    filesave("message", "You", usermessage)
    botresponse=getresponse(usermessage)
    addmessage("bot",botresponse)
    filesave("message", getbotname(), usermessage)
    entry.delete(0,tk.END)
def addmessage(send,message):
  global chatdisplay
  chatdisplay.config(state=tk.NORMAL)
  time=datetime.now().strftime ('%H:%M')
  if send=="You":
    formattedmessage=f"\n [{time}] You: {message}"
    chatdisplay.insert(tk.END, formattedmessage)
    chatdisplay.tag_add("user","end-2l linestart","end-1l")
    chatdisplay.tag_config("user",foreground="White")
  else:
    formattedmessage=f"\n[{time}] {getbotname()}: {message}"
    chatdisplay.insert(tk.END, formattedmessage)
    chatdisplay.tag_add("user","end-3l linestart","end-1l")
    chatdisplay.tag_config("user",foreground="Green")
  chatdisplay.see(tk.END)
  chatdisplay.config(state=tk.DISABLED)
def welcomemessage():
  welcomemessage="Welcome back!"
  addmessage("bot",welcomemessage)
  filesave("message",getbotname(),welcomemessage)
def closing():
  filesave("end")
  AyaanGPTT.destroy
chatdisplay=None
entry=None
AyaanGPTT=tk.Tk()
AyaanGPTT.geometry("2000x970")
AyaanGPTT.title("AyaanGPT!")
AyaanGPTT.config(bg="Black")
mainframe=tk.Frame(AyaanGPTT,bg="black",padx=10,pady=10)
mainframe.pack(fill=tk.BOTH,expand=True)
title=tk.Label(mainframe,text="Welcome To AyaanGPT!",font=("Bold",70),foreground="White",background="Black")
title.pack(pady=(0,10))
chatdisplay=scrolledtext.ScrolledText(mainframe,wrap=tk.WORD,width=100,font=("Aerial",20),fg="white",bg="Black",state=tk.DISABLED)
chatdisplay.pack(fill=tk.BOTH,expand=True,padx=10,pady=10)
userinput=tk.Frame(mainframe,bg="white")
userinput.pack(fill=tk.X)
entry=tk.Entry(userinput,width=20,font=("Times New Roman",35,"italic"))
entry.pack(side=tk.LEFT,fill=tk.X,padx=(0,10),expand=True)
button=tk.Button(userinput,text="Enter",command=sendmessage,width=10,bg="Green",fg="White")
button.pack(side=tk.RIGHT)
filesave("start") 
AyaanGPTT.after(100,welcomemessage)
AyaanGPTT.protocol("WM_DELETE_WINDOW",closing())
AyaanGPTT.mainloop()