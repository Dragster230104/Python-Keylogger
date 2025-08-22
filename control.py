from pynput.mouse import Controller
from pynput.keyboard import Controller

def controlMouse():
    mouse = Controller()
    mouse.position = (10,20) #(left to right, then right to bottom)

def controlKeyboard():
    keyboard = Controller()
    keyboard.type("I am Freaking awesome!")

controlKeyboard()