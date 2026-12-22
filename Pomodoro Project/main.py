from tkinter import *
import math
# ---------------------------- CONSTANTS ------------------------------- #
PINK = "#e2979c"
RED = "#e7305b"
GREEN = "#9bdeac"
YELLOW = "#f7f5dd"
FONT_NAME = "Courier"
WORK_MIN = 25
SHORT_BREAK_MIN = 5
LONG_BREAK_MIN = 20
reps = 0
timer = None

# ---------------------------- TIMER RESET ------------------------------- # 
def reset_timer():
    window.after_cancel(timer)
    canvas.itemconfig(time, text='00:00')
    main_label.config(text='Timer')
    checkmarks.config(text='')
    global reps
    reps = 0
    
# ---------------------------- TIMER MECHANISM ------------------------------- # 
def start_timer():
    
    global reps
    reps += 1
    
    work_sec = WORK_MIN * 60
    short_break_sec = SHORT_BREAK_MIN * 60
    long_break_sec = LONG_BREAK_MIN * 60
    
    if reps % 8 == 0:
        count_down(long_break_sec)
        main_label.config(text='Long Break', fg=RED)
    elif reps % 2 == 0:
        count_down(short_break_sec)
        main_label.config(text='Short Break', fg=PINK)
    else:
        count_down(work_sec)
        main_label.config(text='Work', fg=GREEN)
        
# ---------------------------- COUNTDOWN MECHANISM ------------------------------- # 
def count_down(count):
    
    count_min = math.floor(count / 60)
    count_sec = count % 60
    global reps

    if count_min < 10:
        count_min = f'0{count_min}'
    
    if count_sec < 10:
        count_sec = f'0{count_sec}'
    
    canvas.itemconfig(time, text=f"{count_min}:{count_sec}")
    
    if count > 0:
        global timer
        timer = window.after(1000, count_down, count-1)
    else:
        start_timer()
        current_checks = ''
        work_sessions = math.floor(reps/2)
        for _ in range(work_sessions):
            current_checks += '✔'
        checkmarks.config(text=current_checks)

# ---------------------------- UI SETUP ------------------------------- #
window = Tk()
window.title('Pomodoro')
window.config(padx=100, pady=50, bg=YELLOW)

canvas = Canvas(width=200, height=224, bg=YELLOW, highlightthickness=0)
tomato_img = PhotoImage(file='C:/Users/Sujal/Desktop/Python 100 Days of Code/Pomodoro Project/tomato.png')
canvas.create_image(100, 112, image=tomato_img)
time = canvas.create_text(100, 130, text='00:00', fill='white', font=(FONT_NAME, 35, 'bold'))
canvas.grid(column=1, row=1)

main_label = Label(text='Timer', fg=GREEN, font=('Consolas', 40, 'normal'), bg=YELLOW)
main_label.grid(column=1, row=0)

start_button = Button(text='Start', font=('Arial', 10, 'normal'), command=start_timer)
start_button.grid(column=0, row=2)

reset_button = Button(text='Reset', font=('Arial', 10, 'normal'), command=reset_timer)
reset_button.grid(column=2, row=2)

checkmarks = Label(fg=GREEN, bg=YELLOW, font=(FONT_NAME, 20, 'normal'))
checkmarks.grid(column=1, row=3)

window.mainloop()