from tkinter import PhotoImage
import customtkinter as ctk # library custom tkinter
from pynput.mouse import Controller, Button as MouseButton # mouse library
import keyboard # keyboard detect library
import threading # threading maneger library
import time # library for wait seconds
import os

# ===== CONFIG =====
delay = 100 # ms, delay between a click and other
key = "f6" # key to active auto clicker
active = False # variable to controller if active or no
waiting_key = False # if waiting a new key

mouse = Controller() # get mouse

# ===== FUNCTIONS =====
def active_click(goal=None): # active the auto click
    global active # get global varialble, change for all funcitions

    if goal is None: #
        active = not active # change active to true-false or false-true
    else:
        active = goal # set active to goal

    update_status() # update status for interface
    print(f"Auto click is {active}") # print active

def start_click(): # funcition to start auto clicker
    active_click(True)

def stop_click(): #  funcition to stop auto clicker
    active_click(False)

def click_loop(): # click loop funcition
    global active, delay # gets global variables
    while True: # forever
        if active: # if the auto click is active
            mouse.click(MouseButton.left) # click
        time.sleep(delay / 1000) # wait a miliseconds 

def select_key(): # start select new key
    global waiting_key
    waiting_key = True
    key_button.configure(text="Press a key...")

def on_key_press(event): # funcition to change key
    global key, waiting_key # get global variables

    if waiting_key and event.event_type == "down": # if waiting_key is true and the key touched is down
        waiting_key = False # dont waiting key

        keyboard.remove_hotkey(key) # remove connection between key and function
        key = event.name # gets new key name
        keyboard.add_hotkey(key, active_click) # connect new key in function

        key_button.configure(text=f"Hotkey: {key}") # uptade the text
        print("New key:", key) # print

def update_delay(event=None): # funcition to update delay
    global delay # get global delay
    try:
        value = int(delay_entry.get()) # convert entry to number
        if value > 0: # if this number > 0 
            delay = value # set delay to this number
    except:
        pass

def update_status(): # function to update status(interface)
    if active: # if auto click active
        status_label.configure(text="● ON", text_color="#22c55e") # set to on(that thing down title)
        start_button.configure(state="disabled") # disabled the start button
        stop_button.configure(state="normal") # active the stop button
    else:
        status_label.configure(text="● OFF", text_color="#ef4444") #set to off(that thing down title)
        start_button.configure(state="normal") # active the start button
        stop_button.configure(state="disabled") # disabled the stop button

# ===== THREAD =====
threading.Thread(target=click_loop, daemon=True).start() # create a loop in other threading 

# ===== HOTKEY =====
keyboard.add_hotkey(key, active_click) # connect the base key to the function
keyboard.on_press(on_key_press) # detect forever a key is pressed and connect in on_key_press

# ===== UI =====
ctk.set_appearance_mode("dark") # set inteface mode to dark

app = ctk.CTk() # create a inteface
app.geometry("420x320") # set the interface size
app.title("Auto Clicker") # set interface title
app.resizable(False,False) # block adjust the interface size

# TITLE
title = ctk.CTkLabel(app, text="Miguel_S_ Auto Clicker v2.0", font=("Segoe UI", 22)) # create custom title
title.pack(pady=(15, 5)) # set custom title position

# STATUS
status_label = ctk.CTkLabel(app, text="● OFF", font=("Segoe UI", 14)) # create a text that says when auto clicker is on
status_label.pack(pady=(0, 10)) # set the status label position

#CONFIG FRAME
config_frame = ctk.CTkFrame(app) # create a frame(group of labels and buttons and etc)
config_frame.pack(pady=10, padx=20, fill="x") # set the his position

# HOTKEY
key_button = ctk.CTkButton( #create key button
    config_frame, #inside config frame
    text=f"Hotkey: {key}", # base text
    command=select_key # function when click
)
key_button.pack(pady=10, padx=10, fill="x") # set key button position

# DELAY
delay_label = ctk.CTkLabel(config_frame, text="Delay (ms):") # create delay text
delay_label.pack(anchor="w", padx=10) # set the his position

delay_entry = ctk.CTkEntry(config_frame) # Create a entry for delay(number in ms)
delay_entry.insert(0, "100") # set the base text
delay_entry.pack(pady=(0, 10), padx=10, fill="x") # set the position

delay_entry.bind("<KeyRelease>", update_delay) # forever enter a key in entry, call update_delay

# ===== BUTTONS =====
button_frame = ctk.CTkFrame(app) # create a frame
button_frame.pack(pady=15, padx=20, fill="x")# set a frame position

start_button = ctk.CTkButton( # create start button
    button_frame, # set inside button_frame
    text="Start", # set a text
    command=start_click, # connect to function
    fg_color="#22c55e" # set color
)
start_button.pack(side="left", expand=True, fill="x", padx=(0, 5)) # set his position

stop_button = ctk.CTkButton(# create stop button
    button_frame, # set inside button_frame
    text="Stop", # set a text
    command=stop_click, # connect to function
    fg_color="#ef4444" # set color
)
stop_button.pack(side="right", expand=True, fill="x", padx=(5, 0)) # set his position

# INIT
update_status() # update status for the first time 

app.mainloop() # start interface loop