from tkinter import *
from PIL import Image, ImageTk
import speech_to_text
import action

root = Tk()
root.title("Kavi Ai Assistant")
root.geometry("550x675")
root.resizable(False, False)
root.config(bg="#6F8FAF")

# Function for ASK button
def ask():
    user_val = speech_to_text.speech_to_text()  # get voice input
    bot_val = action.Action(user_val)           # pass input to Action function

    # Display in Text widget
    text.insert(END, "You: " + str(user_val) + "\n")
    if bot_val != None:
        text.insert(END, "Bot: " + str(bot_val) + "\n")
    if bot_val == "Ok sir, shutting down":
        root.destroy()

# Function for DELETE button
def del_text():
    text.delete("1.0", END)

# Function for SEND button (optional)
def send():
    user_val = entry.get()
    bot_val = action.Action(user_val)
    text.insert(END, "You: " + user_val + "\n")
    text.insert(END, "Bot: " + bot_val + "\n")
    entry.delete(0, END)

# Frame for image and label
frame = LabelFrame(root, padx=75, pady=7, borderwidth=3, relief="raised", bg="#6F8FAF")
frame.grid(row=0, column=1, padx=55, pady=10)

text_label = Label(frame, text="Kavi Ai Assistant", font=("Comic Sans MS", 14, "bold"), bg="#356696")
text_label.grid(row=0, column=0, padx=20, pady=10)

image = ImageTk.PhotoImage(Image.open("image/image.jpg"))
image_label = Label(frame, image=image)
image_label.grid(row=1, column=0, pady=20)

# Text box to display conversation
text = Text(root, font=("Courier 10 bold"), bg="#356696")
text.place(x=100, y=375, width=375, height=100)

# Entry for manual input
entry = Entry(root, justify=CENTER)
entry.place(x=100, y=500, width=350, height=30)

# Buttons
Button1 = Button(root, text="ASK", bg="#356696", pady=16, padx=40, borderwidth=3, relief=SOLID, command=ask)
Button1.place(x=70, y=575)

Button2 = Button(root, text="DELETE", bg="#356696", pady=16, padx=40, borderwidth=3, relief=SOLID, command=del_text)
Button2.place(x=225, y=575)

Button3 = Button(root, text="SEND", bg="#356696", pady=16, padx=40, borderwidth=3, relief=SOLID, command=send)
Button3.place(x=400, y=575)

root.mainloop()
