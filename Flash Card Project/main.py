from tkinter import *
import pandas
import random

BACKGROUND_COLOR = "#B1DDC6"
current_card = {}
to_learn = {}

try:
    data = pandas.read_csv('C:/Users/Sujal/Desktop/Python 100 Days of Code/Flash Card Project/data/words_to_learn.csv')
except FileNotFoundError:
    original_data = pandas.read_csv('C:/Users/Sujal/Desktop/Python 100 Days of Code/Flash Card Project/data/french_words.csv')
    to_learn = original_data.to_dict(orient='records')
else:
    to_learn = data.to_dict(orient='records') #orient='records' converts the dictionary into a list of format [{key1:value1}]. Here [{'French':'word', 'English':word}]


def next_card():
    global current_card, flip_timer
    window.after_cancel(flip_timer)
    current_card = random.choice(to_learn)
    canvas.itemconfig(language, text='French', fill='black')
    canvas.itemconfig(word, text=current_card['French'], fill='black')
    canvas.itemconfig(old_image, image=card_front_img)
    flip_timer = window.after(3000, flip_card)


def flip_card():
    global current_card
    canvas.itemconfig(old_image, image=card_back_img)
    canvas.itemconfig(language, text='English', fill='white')
    canvas.itemconfig(word, text=current_card['English'], fill='white')


def is_known():
    to_learn.remove(current_card)
    new_data = pandas.DataFrame(to_learn)
    new_data.to_csv('C:/Users/Sujal/Desktop/Python 100 Days of Code/Flash Card Project/data/words_to_learn.csv', index=False)
    next_card()
    

# Window
window = Tk()
window.title('Flashy')
window.config(padx=50, pady=50, bg=BACKGROUND_COLOR)

# Flipping card the first time
flip_timer = window.after(3000, flip_card)

# Images
card_front_img = PhotoImage(file='C:/Users/Sujal/Desktop/Python 100 Days of Code/Flash Card Project/images/card_front.png')
card_back_img = PhotoImage(file='C:/Users/Sujal/Desktop/Python 100 Days of Code/Flash Card Project/images/card_back.png')
right_img = PhotoImage(file='C:/Users/Sujal/Desktop/Python 100 Days of Code/Flash Card Project/images/right.png')
wrong_img = PhotoImage(file='C:/Users/Sujal/Desktop/Python 100 Days of Code/Flash Card Project/images/wrong.png')

# Canvas
canvas = Canvas(width=800, height=526)
old_image = canvas.create_image(400, 263, image=card_front_img)
canvas.config(bg=BACKGROUND_COLOR, highlightthickness=0)
language = canvas.create_text(400, 150, text='', font=('Arial', 40, 'italic'))
word = canvas.create_text(400, 263, text='', font=('Arial', 60, 'bold'))
canvas.grid(row=0, column=0, columnspan=2)

# Buttons
right_button = Button(image=right_img, highlightthickness=0, command=is_known)
right_button.grid(column=1, row=1)
wrong_button = Button(image=wrong_img, highlightthickness=0, command=next_card)
wrong_button.grid(column=0, row=1)

next_card()

window.mainloop()