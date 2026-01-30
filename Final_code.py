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
import matplotlib.pyplot as plt
import pygame
##from Emotion_reconition import emotion

r = sr.Recognizer()

number_of_question = 1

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

def login():

    username = username_entry.get()
    password = password_entry.get()

    # Check if username and password are correct
    if username == "admin" and password == "password":
        messagebox.showinfo("Login Successful", "Welcome, " + username + "!")
        create_test_window()
    elif username == "megha" and password == "pass":
        messagebox.showinfo("Login Successful", "Welcome, " + username + "!")
        create_test_window()
    else:
        messagebox.showerror("Login Failed", "Invalid username or password")

def create_test_window():
    test_window = tk.Toplevel(root)
    test_window.title("Select Test")

    test_type_label = tk.Label(test_window, text="Select Test Type:")
    test_type_label.pack(pady=5)

    test_types = ['Technical', 'Communication']
    global test_type_var
    test_type_var = tk.StringVar(value=test_types[0])
    test_type_dropdown = tk.OptionMenu(test_window, test_type_var, *test_types)
    test_type_dropdown.pack(pady=5)

    technical_subject_label = tk.Label(test_window, text="Select Technical Subject:")
    technical_subject_label.pack(pady=5)

    technical_subjects = ['Java', 'DSA', 'DSP']
    global technical_subject_var
    technical_subject_var = tk.StringVar(value=technical_subjects[0])
    technical_subject_dropdown = tk.OptionMenu(test_window, technical_subject_var, *technical_subjects)
    technical_subject_dropdown.pack(pady=5)

    start_button = tk.Button(test_window, text="Start Test", command=start_test)
    start_button.pack(pady=5)

# Login window
root = tk.Tk()
root.title("Login")

# Function to center the window on the screen
def center_window(window, width, height):
    screen_width = window.winfo_screenwidth()
    screen_height = window.winfo_screenheight()
    x = (screen_width // 2) - (width // 2)
    y = (screen_height // 2) - (height // 2)
    window.geometry(f'{width}x{height}+{x}+{y}')

# Center the login window on the screen
center_window(root, 300, 200)

# Load and resize the background image
bg_image = Image.open("log.png")
bg_image = bg_image.resize((1500, 1300))
bg_photo = ImageTk.PhotoImage(bg_image)

# Create a label to display the background image
bg_label = tk.Label(root, image=bg_photo)
bg_label.place(x=0, y=0, relwidth=1, relheight=1)

username_label = tk.Label(root, text="Username:")
username_label.grid(row=0, column=0, padx=5, pady=5)

username_entry = tk.Entry(root)
username_entry.grid(row=0, column=1, padx=5, pady=5)

password_label = tk.Label(root, text="Password:")
password_label.grid(row=1, column=0, padx=5, pady=5)

password_entry = tk.Entry(root, show="*")
password_entry.grid(row=1, column=1, padx=5, pady=5)

login_button = tk.Button(root, text="Login", command=login)
login_button.grid(row=2, column=0, columnspan=2, padx=5, pady=5)

root.mainloop()
