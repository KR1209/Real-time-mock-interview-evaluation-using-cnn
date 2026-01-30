import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk  
import random
import numpy as np
from gtts import gTTS
import os
import speech_recognition as sr
import time
import csv
from tkinter import font
import matplotlib.pyplot as plt
import pygame
##from Emotion_reconition import emotion

r = sr.Recognizer()

number_of_question = 2

def center_window(window, width, height):
    """
    Center the given window on the screen.
    :param window: The window to center
    :param width: Desired width of the window
    :param height: Desired height of the window
    """
    screen_width = window.winfo_screenwidth()
    screen_height = window.winfo_screenheight()
    x = (screen_width // 2) - (width // 2)
    y = (screen_height // 2) - (height // 2)
    window.geometry(f"{width}x{height}+{x}+{y}")

def speach():
    while True:
        try:
            print('start speaking...')
            with sr.Microphone() as source1:
                r.adjust_for_ambient_noise(source1, duration=2)
                audio2 = r.listen(source1)
                print("Stop speaking until getting response...!")
                MyText = r.recognize_google(audio2)
                MyText = MyText.lower()
                print("you: " + MyText)
                time.sleep(0.2)
                return MyText
        except sr.RequestError as e:
            print("Could not request results; {0}".format(e))
        except sr.UnknownValueError:
            print("unknown error occurred")

def Text_to_speech(Message):
    # Initialize pygame mixer
    pygame.mixer.init()

    # Create a temporary file path
    temp_file = 'temp.mp3'

    # Generate the speech and save it to the temporary file
    speech = gTTS(text=Message)
    speech.save(temp_file)

    # Load and play the temporary file
    pygame.mixer.music.load(temp_file)
    pygame.mixer.music.play()

    # Wait until sound finishes playing
    while pygame.mixer.music.get_busy():
        pygame.time.Clock().tick(10)

    # Quit pygame mixer
    pygame.mixer.quit()

    # Remove the temporary file
    os.remove(temp_file)

def jaccard_similarity(x, y):
    intersection_cardinality = len(set.intersection(*[set(x), set(y)]))
    union_cardinality = len(set.union(*[set(x), set(y)]))
    return intersection_cardinality / float(union_cardinality)

def start_test():
    global score_data1, score_data2, test
    ch = test_type_var.get()
    if ch == 'Technical':
        ch1 = technical_subject_var.get()
        if ch1 == 'Java':
            test = 'Java'
            questions = javaques
            answers = javaans
        elif ch1 == 'DSA':
            test = 'DSA'
            questions = dsques
            answers = dsans
        elif ch1 == 'DSP':
            test = 'DSP'
            questions = dspques
            answers = dspans
    elif ch == 'Communication':
        test = 'Communication'
        questions = comques
        answers = comans

    score_data1, score_data2 = 0, 0
    for i in range(number_of_question):
        print(questions[i])
        Text_to_speech(questions[i])
        ans = speach()
        
        print('Your Answer:', ans)
        score_data1 += jaccard_similarity(ans, answers[i])

##        Emotion score logic can be added here

        from Emotion_reconition import emotion

        em_score = emotion()  # Assuming emotion() returns the emotion score
        if em_score is not None:
            score_data2 += em_score

    score_data1 /= number_of_question
    score_data2 /= number_of_question
    display_result()

def display_result():
    plt.bar([test, 'Emotion score'], [score_data1, score_data2], color=['red', 'blue'])
    plt.xlabel('Test', fontweight='bold', fontsize=15)
    plt.ylabel('Predicted Score', fontweight='bold', fontsize=15)
    plt.title('Test Results')
    plt.show()

# Load questions from CSV files
with open('java.csv', encoding='ISO-8859-1') as f:
    reader = csv.reader(f)
    javaques = [row[0] for row in reader]

with open('java.csv', encoding='ISO-8859-1') as f:
    reader = csv.reader(f)
    javaans = [row[1] for row in reader]

with open('ds.csv', encoding='ISO-8859-1') as f:
    reader = csv.reader(f)
    dsques = [row[0] for row in reader]

with open('ds.csv', encoding='ISO-8859-1') as f:
    reader = csv.reader(f)
    dsans = [row[1] for row in reader]

with open('dsp.csv', encoding='ISO-8859-1') as f:
    reader = csv.reader(f)
    dspques = [row[0] for row in reader]

with open('dsp.csv', encoding='ISO-8859-1') as f:
    reader = csv.reader(f)
    dspans = [row[1] for row in reader]

with open('commu.csv', encoding='ISO-8859-1') as f:
    reader = csv.reader(f)
    comques = [row[0] for row in reader]

with open('commu.csv', encoding='ISO-8859-1') as f:
    reader = csv.reader(f)
    comans = [row[1] for row in reader]

def login_action():
    username = username_entry.get()
    password = password_entry.get()
    
    # Check if username and password are correct
    if username == "admin" and password == "password":
        messagebox.showinfo("Login Successful", f"Welcome, {username}!")
        create_test_window()  # Proceed to test window
    elif username == "keer" and password == "pass":
        messagebox.showinfo("Login Successful", f"Welcome, {username}!")
        create_test_window()  # Proceed to test window
    else:
        messagebox.showerror("Login Failed", "Invalid username or password")

# Function to create the test window with a solid background
def create_test_window():
    test_window = tk.Toplevel(root)
    test_window.title("EmotionTracker")
    test_window.geometry("400x300")
    
    # Create a solid background color (charcoal gray)
    test_window.config(bg="#36454F")  # Set the background to charcoal gray
    
    # Header Frame
    header_frame = tk.Frame(test_window, bg="#36454F", relief="flat", height=60)  # Charcoal gray background
    header_frame.pack(fill="x", side="top")

    # Header Label
    header_label = tk.Label(
        header_frame, 
        text="EmotionTracker", 
        bg="#36454F",  # Charcoal gray background
        fg="#ffffff",  # White text
        font=("Arial", 20, "bold"), 
        pady=10
    )
    header_label.pack()

    # Main content for test selection
    test_label = tk.Label(test_window, text="Welcome to the Test Page", font=("Arial", 22), bg="#36454F", fg="#ffffff")
    test_label.pack(pady=20)

    test_type_label = tk.Label(test_window, text="Select Test Type:", font=("Arial", 20), bg="#36454F", fg="#ffffff")
    test_type_label.pack(pady=5)

    test_types = ['Technical', 'Communication']
    global test_type_var
    test_type_var = tk.StringVar(value=test_types[0])
    custom_font = font.Font(family="Arial", size=12, weight="bold")
    test_type_dropdown = tk.OptionMenu(test_window, test_type_var, *test_types)
    test_type_dropdown.config(font=custom_font)
    test_type_dropdown.pack(pady=5)

    technical_subject_label = tk.Label(test_window, text="Select Technical Subject:", font=("Arial", 20), bg="#36454F", fg="#ffffff")
    technical_subject_label.pack(pady=5)

    technical_subjects = ['Java', 'DSA', 'DSP']
    global technical_subject_var
    technical_subject_var = tk.StringVar(value=technical_subjects[0])
    custom_font_technical = font.Font(family="Arial", size=12, weight="bold")
    technical_subject_dropdown = tk.OptionMenu(test_window, technical_subject_var, *technical_subjects)
    technical_subject_dropdown.config(font=custom_font_technical)
    technical_subject_dropdown.pack(pady=5)

    start_button = tk.Button(test_window, text="Start Test", command=start_test, font=("Arial", 20))
    start_button.pack(pady=5)


# Charcoal Gray to Soft White Gradient
def draw_gradient():
    width = root.winfo_width()
    height = root.winfo_height()
    for i in range(height):
        r = 54 + int((240 - 54) * (i / height))  # Subtle gray to white transition
        g = 69 + int((240 - 69) * (i / height))  # Balanced color tones
        b = 79 + int((240 - 79) * (i / height))  # Smooth shift
        color = f"#{r:02x}{g:02x}{b:02x}"
        canvas.create_line(0, i, width, i, fill=color)



# Function to update the gradient dynamically on window resize
def update_gradient(event):
    canvas.delete("all")
    draw_gradient()

# Main window
root = tk.Tk()
root.title("EmotionTracker Login")
root.geometry("800x600")  # Initial size
root.minsize(800, 600)    # Minimum window size

# Canvas for the gradient background
canvas = tk.Canvas(root, highlightthickness=0)
canvas.pack(fill="both", expand=True)

# Draw the initial gradient and bind resize event
draw_gradient()
root.bind("<Configure>", update_gradient)

# Header Frame
header_frame = tk.Frame(root, bg="#2E1C47", relief="flat", height=60)
header_frame.place(relx=0, rely=0, relwidth=1) 

# Header Label
header_label = tk.Label(
    header_frame, 
    text="EmotionTracker", 
    bg="#2E1C47", 
    fg="#ffffff", 
    font=("Arial", 20, "bold"), 
    pady=10
)
header_label.pack()

# Login Frame
frame = tk.Frame(root, bg="#ffffff", relief="flat", bd=10)
frame.place(relx=0.5, rely=0.5, anchor="center", width=350, height=250)

# Login Title
title = tk.Label(frame, text="Login Page", bg="#ffffff", font=("Arial", 16, "bold"))
title.grid(row=0, column=0, columnspan=2, pady=(10, 20))

# Username Label and Entry
username_label = tk.Label(frame, text="Username:", bg="#ffffff", font=("Arial", 12))
username_label.grid(row=1, column=0, padx=10, pady=10, sticky="w")
username_entry = tk.Entry(frame, font=("Arial", 12), width=25)
username_entry.grid(row=1, column=1, padx=10, pady=10)

# Password Label and Entry
password_label = tk.Label(frame, text="Password:", bg="#ffffff", font=("Arial", 12))
password_label.grid(row=2, column=0, padx=10, pady=10, sticky="w")
password_entry = tk.Entry(frame, show="*", font=("Arial", 12), width=25)
password_entry.grid(row=2, column=1, padx=10, pady=10)

# Login Button
login_button = tk.Button(
    frame,
    text="Login",
    bg="#004e92",
    fg="#ffffff",
    font=("Arial", 12, "bold"),
    relief="flat",
    width=15,
    command=login_action,
)
login_button.grid(row=3, column=0, columnspan=2, pady=(20, 10))

# Run the application
root.mainloop()
